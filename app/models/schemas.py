from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ChatRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    message: str = Field(min_length=1, max_length=2_000, description="Contents of the message.")
    session_id: UUID | None = Field(default=None, description="Session ID of the conversation.")


class ChatResponse(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    reply: str = Field(min_length=1, description="Reply of the LLM to the customer")
    session_id: UUID = Field(description="Session ID of the conversation.")
