RANGE_FILTERS = {
    "experience": {
        "mongo_field": "workExperience.acquiredExperienceInMonths",
        "min_attr": "minExperienceInMonths",
        "max_attr": "maxExperienceInMonths"
    }
}

DATE_FILTERS = {
    "creationDate": {
        "mongo_field": "creationDate",
        "after_attr": "createdAfter",
        "before_attr": "createdBefore"
    }
}
ENUM_FILTERS = {
    "resumeState": {
        "mongo_field": "resumeState"
    }
}