from validator import validate_output


test_cases = [
    {
        "name": "Valid response",
        "data": {
            "job_role": "Python Developer Intern",
            "required_skills": ["Python", "SQL"],
            "stipend": 10000,
            "duration_months": 3,
            "is_paid": True
        }
    },
    {
        "name": "Negative stipend",
        "data": {
            "job_role": "Python Developer Intern",
            "required_skills": ["Python", "SQL"],
            "stipend": -5000,
            "duration_months": 3,
            "is_paid": True
        }
    },
    {
        "name": "Incorrect stipend type",
        "data": {
            "job_role": "Python Developer Intern",
            "required_skills": ["Python", "SQL"],
            "stipend": "ten thousand",
            "duration_months": 3,
            "is_paid": True
        }
    },
    {
        "name": "Empty skills",
        "data": {
            "job_role": "Python Developer Intern",
            "required_skills": [],
            "stipend": 10000,
            "duration_months": 3,
            "is_paid": True
        }
    },
    {
        "name": "Zero duration",
        "data": {
            "job_role": "Python Developer Intern",
            "required_skills": ["Python", "SQL"],
            "stipend": 10000,
            "duration_months": 0,
            "is_paid": True
        }
    },
    {
        "name": "Missing job role",
        "data": {
            "required_skills": ["Python", "SQL"],
            "stipend": 10000,
            "duration_months": 3,
            "is_paid": True
        }
    }
]


for test in test_cases:

    print(f"\nTesting: {test['name']}")

    result = validate_output(test["data"])

    if isinstance(result, Exception):
        print("REJECTED")
    else:
        print("ACCEPTED")