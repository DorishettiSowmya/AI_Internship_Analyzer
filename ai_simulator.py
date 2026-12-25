
import json

# Change this to True to test repeated failures
FORCE_REPAIR_FAILURE = False


def simulate_ai_response(previous_response=None, validation_error=None):

    # First AI response
    if previous_response is None:

        print("\nAI is generating internship details...")

        return {
            "job_role": "Python Developer Intern",
            "required_skills": ["Python", "SQL"],
            "stipend": -5000,
            "duration_months": 3,
            "is_paid": True
        }

    # Prepare repair prompt
    repair_prompt = f"""
    Your previous response failed validation.

    Previous incorrect response:
    {json.dumps(previous_response, indent=4)}

    Validation error:
    {validation_error}

    Instructions:
    1. Correct the invalid values.
    2. Do not change unrelated fields.
    3. Follow the required schema.
    4. Return valid JSON only.
    """

    print("\nRepair prompt prepared:")
    print(repair_prompt)

    print("\nAI is repairing the previous response...")

    # Simulate failed repairs when testing failure handling
    if FORCE_REPAIR_FAILURE:

        return {
            "job_role": "Python Developer Intern",
            "required_skills": ["Python", "SQL"],
            "stipend": -2000,
            "duration_months": 3,
            "is_paid": True
        }

    # Simulate successful repair
    return {
        "job_role": "Python Developer Intern",
        "required_skills": ["Python", "SQL"],
        "stipend": 10000,
        "duration_months": 3,
        "is_paid": True
    }