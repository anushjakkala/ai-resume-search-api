from app.domain.validation.validation_registry import (
    VALIDATION_REGISTRY
)


class ExpansionValidatorService:

    VALIDATION_REGISTRY = (
        VALIDATION_REGISTRY
    )

    def validate(
        self,
        entity_type: str,
        terms: list[str]
    ) -> list[str]:

        allowed_terms = (
            self.VALIDATION_REGISTRY.get(
                entity_type
            )
        )

        if not allowed_terms:
            return terms

        allowed_terms = {
            term.strip().lower()
            for term in allowed_terms
        }

        return [
            term
            for term in terms
            if term.strip().lower()
            in allowed_terms
        ]


expansion_validator_service = (
    ExpansionValidatorService()
)