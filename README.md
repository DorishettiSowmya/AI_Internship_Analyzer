# AI Internship Analyzer – Structured Output Validator

## Overview

AI Internship Analyzer is a Python-based project that demonstrates how to generate, validate, and repair structured AI-style outputs.

The project uses Pydantic to validate internship information against a predefined schema. If the generated response contains invalid data, the application detects the error, prepares a repair prompt, and retries up to a maximum of three attempts.

**Note:** This version uses simulated AI responses. Live API integration is not included.

## Problem Statement

AI-generated responses may contain incorrect data, missing fields, or unexpected data types.

This project demonstrates how to handle these problems using structured output validation and a retry-and-repair mechanism.

## Technologies Used

- Python
- Pydantic
- JSON
- Git and GitHub

## Project Structure

```text
AI_Internship_Analyzer/
│
├── main.py
├── schema.py
├── validator.py
├── ai_simulator.py
├── test_schema.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Schema Design

The project defines an `InternshipDetails` schema with the following fields:

| Field | Data Type | Validation |
|---|---|---|
| job_role | String | Cannot be empty |
| required_skills | List | Cannot be empty |
| stipend | Integer | Must be zero or greater |
| duration_months | Integer | Must be greater than zero |
| is_paid | Boolean | Must be a Boolean |

## How It Works

1. The simulator generates an internship response.
2. Pydantic validates the response.
3. Invalid responses are rejected.
4. The application captures the validation error.
5. A repair prompt is constructed using the previous response and validation error.
6. The simulator returns a corrected response.
7. The corrected response is validated again.
8. The application stops after successful validation or three unsuccessful attempts.

## Installation

Clone the repository:

```bash
git clone https://github.com/DorishettiSowmya/AI_Internship_Analyzer.git
```

Navigate into the project:

```bash
cd AI_Internship_Analyzer
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the Application

```bash
python main.py
```

## Run Validation Tests

```bash
python test_schema.py
```

## Example Output

The initial simulated response contains an invalid stipend:

```json
{
    "job_role": "Python Developer Intern",
    "required_skills": ["Python", "SQL"],
    "stipend": -5000,
    "duration_months": 3,
    "is_paid": true
}
```

The validator rejects the response because the stipend cannot be negative.

The application then prepares a repair prompt and receives a corrected simulated response:

```json
{
    "job_role": "Python Developer Intern",
    "required_skills": ["Python", "SQL"],
    "stipend": 10000,
    "duration_months": 3,
    "is_paid": true
}
```

The corrected response passes validation.

## Testing

The project includes tests for:

- Valid responses
- Negative stipend
- Incorrect stipend data type
- Empty skills list
- Zero duration
- Missing job role

It also demonstrates successful repair and maximum retry handling.

## Learning Outcomes

Through this project, I explored:

- Structured data using JSON
- Schema design with Pydantic
- Data validation and error handling
- Retry mechanisms
- Repair prompt construction
- Handling invalid outputs

## Future Improvements

- Integrate a live AI API.
- Accept real internship descriptions as input.
- Extract internship information automatically.
- Add a user-friendly interface.
- Store validated internship information.

## Author

**Sowmya Dorishetti**

B.Tech – Computer Science and Machine Learning