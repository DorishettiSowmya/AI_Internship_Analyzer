from ai_simulator import simulate_ai_response
from validator import validate_output


MAX_ATTEMPTS = 3

ai_response = None
validation_error = None
validated_data = None


for attempt in range(1, MAX_ATTEMPTS + 1):

    print(f"\nAttempt {attempt}")

    # Generate AI response
    ai_response = simulate_ai_response(
        previous_response=ai_response,
        validation_error=validation_error
    )

    # Validate AI response
    result = validate_output(ai_response)

    if isinstance(result, Exception):

        print("\nInvalid AI response!")
        print(result)

        validation_error = result

    else:

        print("\nValid internship details!")
        print(result)

        validated_data = result
        break


# Display final result
if validated_data is None:

    print("\nMaximum attempts reached!")
    print("Could not generate valid internship details.")

else:

    print("\nApplication completed successfully!")