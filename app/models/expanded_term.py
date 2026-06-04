from pydantic import BaseModel


class ExpandedTerm(BaseModel):
    originalTerm: str
    expandedTerms: list[str]