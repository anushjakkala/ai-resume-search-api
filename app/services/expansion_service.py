from app.services.taxonomy_service import (
    taxonomy_service
)
from app.services.expansion_validator_service import (
    expansion_validator_service
)


class ExpansionService:

    ENTITY_LOOKUP_MAP = {
        "jobTitles": (
            taxonomy_service.get_job_title
        ),
        "skills": (
            taxonomy_service.get_skill
        ),
        "certifications": (
            taxonomy_service.get_certification
        ),
        "education": (
            taxonomy_service.get_education
        )
    }

    def expand(
        self,
        entity_type: str,
        original_term: str,
        llm_terms: list[str]
    ) -> list[str]:

        lookup_function = (
            self.ENTITY_LOOKUP_MAP.get(
                entity_type
            )
        )

        taxonomy_entry = (
            lookup_function(
                original_term
            )
            if lookup_function
            else None
        )

        expanded_terms = [
            original_term
        ]

        if taxonomy_entry:

            expanded_terms.append(
                taxonomy_entry["canonical"]
            )

            expanded_terms.extend(
                taxonomy_entry["synonyms"]
            )

        expanded_terms.extend(
            llm_terms
        )

        expanded_terms = list(
            dict.fromkeys(
                expanded_terms
            )
        )

        return (
            expansion_validator_service.validate(
                entity_type,
                expanded_terms
            )
        )

expansion_service = ExpansionService()