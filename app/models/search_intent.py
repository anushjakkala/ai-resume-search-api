from pydantic import BaseModel, Field
from typing import Optional

from app.models.expanded_term import (
    ExpandedTerm
)


class SearchIntent(BaseModel):

    skills: list[ExpandedTerm] = Field(
        default_factory=list
    )

    jobTitles: list[ExpandedTerm] = Field(
        default_factory=list
    )

    companies: list[ExpandedTerm] = Field(
        default_factory=list
    )

    education: list[ExpandedTerm] = Field(
        default_factory=list
    )

    certifications: list[ExpandedTerm] = Field(
        default_factory=list
    )

    minExperienceInMonths: Optional[int] = None

    maxExperienceInMonths: Optional[int] = None

    resumeState: Optional[str] = None

    createdAfter: Optional[str] = None

    createdBefore: Optional[str] = None