"""Pydantic models for request/response validation."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class Message(BaseModel):
    """Chat message model."""

    role: Literal["system", "user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    """Chat request model."""

    session_id: str | None = None
    messages: list[Message]
    stream: bool = False
    model: str | None = None
    temperature: float | None = None
    max_tokens: int | None = None


class ChatResponse(BaseModel):
    """Chat response model."""

    session_id: str
    message: Message
    created_at: datetime = Field(default_factory=datetime.utcnow)


class SessionCreate(BaseModel):
    """Session creation request."""

    name: str | None = None
    system_prompt: str | None = "You are a helpful AI assistant."


class SessionResponse(BaseModel):
    """Session response model."""

    session_id: str
    name: str | None
    created_at: datetime
    message_count: int = 0
    system_prompt: str


class HealthResponse(BaseModel):
    """Health check response."""

    status: str
    environment: str
    version: str
