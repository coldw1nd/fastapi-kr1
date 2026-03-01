import re
from pydantic import BaseModel, Field, field_validator

class User14(BaseModel):
    name: str
    id: int

class User15(BaseModel):
    name: str
    age: int

class Feedback(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    message: str = Field(min_length=10, max_length=500)

    @field_validator('message')
    @classmethod
    def validate_message(cls, v: str) -> str:
        pattern = r"(?i)(кринж|рофл|вайб)"
        if re.search(pattern, v):
            raise ValueError("Использование недопустимых слов")
        return v