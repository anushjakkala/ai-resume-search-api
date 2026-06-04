from app.domain.ranking.ranking_weights import (
    RANKING_WEIGHTS
)

from app.domain.ranking.skill_fields import (
    SKILL_RANKING_FIELDS
)

from app.core.logger import (
    logger
)


class RankingService:

    RANKING_WEIGHTS = RANKING_WEIGHTS

    def score(
        self,
        resume: dict,
        intent
    ) -> float:

        job_title_score = self._score_job_title(
            resume,
            intent
        )

        skill_score = self._score_skills(
            resume,
            intent
        )

        total_score = (
            job_title_score +
            skill_score
        )

        logger.debug(
            f"Resume={resume.get('firstName')} "
            f"JobTitleScore={job_title_score} "
            f"SkillScore={skill_score} "
            f"TotalScore={total_score}"
        )

        return total_score

    def _score_job_title(
        self,
        resume: dict,
        intent
    ) -> float:

        job_title = (
            resume.get(
                "jobTitle",
                ""
            )
            .strip()
            .lower()
        )

        requested_titles = set()

        for title in intent.jobTitles or []:

            requested_titles.add(
                title.originalTerm.lower()
            )

            requested_titles.update(
                term.lower()
                for term in title.expandedTerms
            )

        if job_title in requested_titles:

            return self.RANKING_WEIGHTS[
                "jobTitle"
            ]

        return 0.0

    def _score_skills(
        self,
        resume: dict,
        intent
    ) -> float:

        requested_skills = set()

        for skill in intent.skills or []:

            requested_skills.add(
                skill.originalTerm.lower()
            )

            requested_skills.update(
                term.lower()
                for term in skill.expandedTerms
            )

        if not requested_skills:
            return 0.0

        matched_skills = set()

        for field in SKILL_RANKING_FIELDS:

            for skill_item in resume.get(
                field,
                []
            ):

                skill_name = (
                    skill_item.get(
                        "skillName",
                        ""
                    )
                    .strip()
                    .lower()
                )

                if skill_name in requested_skills:

                    matched_skills.add(
                        skill_name
                    )

        if not matched_skills:
            return 0.0

        return (
            len(matched_skills)
            / len(requested_skills)
        ) * self.RANKING_WEIGHTS[
            "skills"
        ]

    def rank(
        self,
        resumes: list,
        intent
    ):

        ranked = []

        for resume in resumes:

            ranked.append(
                {
                    "score": self.score(
                        resume,
                        intent
                    ),
                    "resume": resume
                }
            )

        ranked.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return ranked


ranking_service = RankingService()