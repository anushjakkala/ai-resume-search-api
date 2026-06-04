from app.models.search_intent import SearchIntent

from app.builders.search_fields import (
    SKILL_FIELDS,
    JOB_TITLE_FIELDS,
    COMPANY_FIELDS,
    EDUCATION_FIELDS,
    CERTIFICATION_FIELDS
)

from app.builders.filter_registry import (
    RANGE_FILTERS,ENUM_FILTERS,DATE_FILTERS
)
from app.services.expansion_service import (
    expansion_service
)
import re

class MongoQueryBuilder:

    FIELD_MAPPING = {
        "skills": SKILL_FIELDS,
        "jobTitles": JOB_TITLE_FIELDS,
        "companies": COMPANY_FIELDS,
        "education": EDUCATION_FIELDS,
        "certifications": CERTIFICATION_FIELDS
    }
    PARTIAL_MATCH_FIELDS = {
    "resumeSummary",
    "resumeEducationData.resumeSummary"
}

    @classmethod
    def build(
        cls,
        intent: SearchIntent
    ) -> dict:

        filters = []

        for model_field, search_fields in cls.FIELD_MAPPING.items():

            values = getattr(
                intent,
                model_field
            )

            if not values:
                continue

            expanded_terms = []

            for value in values:

                expanded_terms.extend(
                    expansion_service.expand(
                        model_field,
                        value.originalTerm,
                        value.expandedTerms
                    )
                )

            expanded_terms = list(
                dict.fromkeys(
                    expanded_terms
                )
            )

            or_conditions = []

            for field in search_fields:

                for term in expanded_terms:

                    if field in cls.PARTIAL_MATCH_FIELDS:

                        pattern = re.escape(term)

                    else:

                        pattern = f"^{re.escape(term)}$"

                    or_conditions.append(
                        {
                            field: {
                                "$regex": pattern,
                                "$options": "i"
                            }
                        }
                    )

                    if or_conditions:
                            filters.append(
                                {
                                    "$or": or_conditions
                                }
                            )

        for config in RANGE_FILTERS.values():

            min_value = getattr(
                intent,
                config["min_attr"]
            )

            max_value = getattr(
                intent,
                config["max_attr"]
            )

            range_query = {}

            if min_value is not None:
                range_query["$gte"] = min_value

            if max_value is not None:
                range_query["$lte"] = max_value

            if range_query:

                filters.append(
                    {
                        config["mongo_field"]:
                            range_query
                    }
                )
        for model_field, config in ENUM_FILTERS.items():

            value = getattr(
                intent,
                model_field
            )

            if value is None:
                continue

            filters.append(
                {
                    config["mongo_field"]:
                        value.upper()
                }
            )
        for config in DATE_FILTERS.values():

            after_value = getattr(
                intent,
                config["after_attr"]
            )

            before_value = getattr(
                intent,
                config["before_attr"]
            )

            date_query = {}

            if after_value:
                date_query["$gte"] = after_value

            if before_value:
                date_query["$lte"] = before_value

            if date_query:

                filters.append(
                    {
                        config["mongo_field"]:
                            date_query
                    }
                )

        if filters:
            return {
                "$and": filters
            }

        return {}