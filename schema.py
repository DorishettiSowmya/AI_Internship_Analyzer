from pydantic import BaseModel, Field


class InternshipDetails(BaseModel):

    job_role: str = Field(min_length=1)

    required_skills: list[str] = Field(min_length=1)

    stipend: int = Field(ge=0)

    duration_months: int = Field(gt=0)

    is_paid: bool