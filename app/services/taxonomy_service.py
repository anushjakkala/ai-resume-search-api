from app.domain.job_title_taxonomy import (
    JOB_TITLE_TAXONOMY
)

from app.domain.skill_taxonomy import (
    SKILL_TAXONOMY
)

from app.domain.certification_taxonomy import (
    CERTIFICATION_TAXONOMY
)

from app.domain.education_taxonomy import (
    EDUCATION_TAXONOMY
)


class TaxonomyService:

    @staticmethod
    def get_job_title(
        term: str
    ):
        return JOB_TITLE_TAXONOMY.get(
            term.lower()
        )

    @staticmethod
    def get_skill(
        term: str
    ):
        return SKILL_TAXONOMY.get(
            term.lower()
        )

    @staticmethod
    def get_certification(
        term: str
    ):
        return CERTIFICATION_TAXONOMY.get(
            term.lower()
        )

    @staticmethod
    def get_education(
        term: str
    ):
        return EDUCATION_TAXONOMY.get(
            term.lower()
        )


taxonomy_service = TaxonomyService()