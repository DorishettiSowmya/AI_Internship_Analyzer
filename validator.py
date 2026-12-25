from pydantic import ValidationError
from schema import InternshipDetails


def validate_output(ai_response):

    try:
        validated_data = InternshipDetails.model_validate(ai_response)

        return validated_data

    except ValidationError as error:

        return error