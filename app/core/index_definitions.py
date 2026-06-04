INDEX_DEFINITIONS = [
    {
        "fields": [("jobTitle", 1)],
        "name": "idx_job_title"
    },
    {
        "fields": [("jobTitles", 1)],
        "name": "idx_job_titles"
    },
    {
        "fields": [
            ("candidateSkillsList.skillName", 1)
        ],
        "name": "idx_candidate_skills"
    },
    {
        "fields": [
            ("hardSkillsList.skillName", 1)
        ],
        "name": "idx_hard_skills"
    },
    {
        "fields": [
            ("softSkillsList.skillName", 1)
        ],
        "name": "idx_soft_skills"
    },
    {
        "fields": [
            ("workExperience.companyName", 1)
        ],
        "name": "idx_company_name"
    }
]