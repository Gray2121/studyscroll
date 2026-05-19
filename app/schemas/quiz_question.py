from pydantic import BaseModel, ConfigDict, field_validator


class QuizQuestionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    position: int
    question_type: str
    content: dict
    source_card_id: str | None

    @field_validator("content", mode="before")
    @classmethod
    def strip_correct_answer(cls, v) -> dict:
        if isinstance(v, dict):
            v = dict(v)
            v.pop("correct_answer", None)
            return v
        return v
