"""ChatKit service for managing chat sessions and OpenAI integration."""

import json
from collections.abc import AsyncIterator
from datetime import datetime
from uuid import uuid4

from openai import AsyncOpenAI

from app.config import get_settings
from app.models import Message, SessionResponse


class ChatSession:
    """Represents a chat session with message history."""

    def __init__(
        self,
        session_id: str,
        system_prompt: str = "You are a helpful AI assistant.",
        name: str | None = None,
    ):
        self.session_id = session_id
        self.name = name or f"Session {session_id[:8]}"
        self.system_prompt = system_prompt
        self.messages: list[Message] = [Message(role="system", content=system_prompt)]
        self.created_at = datetime.utcnow()

    def add_message(self, message: Message) -> None:
        """Add a message to the session history."""
        if message.role != "system":
            self.messages.append(message)

    def get_messages(self) -> list[Message]:
        """Get all messages in the session."""
        return self.messages

    def to_response(self) -> SessionResponse:
        """Convert to SessionResponse model."""
        return SessionResponse(
            session_id=self.session_id,
            name=self.name,
            created_at=self.created_at,
            message_count=len([m for m in self.messages if m.role != "system"]),
            system_prompt=self.system_prompt,
        )


class ChatKitService:
    """Service for managing chat sessions and OpenAI interactions."""

    def __init__(self):
        settings = get_settings()
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)
        self.sessions: dict[str, ChatSession] = {}
        self.default_model = settings.openai_model
        self.default_temperature = settings.openai_temperature
        self.default_max_tokens = settings.openai_max_tokens

    def create_session(
        self, name: str | None = None, system_prompt: str = "You are a helpful AI assistant."
    ) -> ChatSession:
        """Create a new chat session."""
        session_id = str(uuid4())
        session = ChatSession(session_id=session_id, system_prompt=system_prompt, name=name)
        self.sessions[session_id] = session
        return session

    def get_session(self, session_id: str) -> ChatSession | None:
        """Get an existing chat session."""
        return self.sessions.get(session_id)

    def list_sessions(self) -> list[ChatSession]:
        """List all chat sessions."""
        return list(self.sessions.values())

    def delete_session(self, session_id: str) -> bool:
        """Delete a chat session."""
        if session_id in self.sessions:
            del self.sessions[session_id]
            return True
        return False

    async def chat_completion(
        self,
        messages: list[Message],
        session: ChatSession | None = None,
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> Message:
        """Get chat completion from OpenAI."""
        # Prepare messages for OpenAI API
        api_messages = [{"role": m.role, "content": m.content} for m in messages]

        # Use session messages if session is provided
        if session:
            api_messages = [{"role": m.role, "content": m.content} for m in session.get_messages()]

        # Call OpenAI API
        response = await self.client.chat.completions.create(
            model=model or self.default_model,
            messages=api_messages,
            temperature=temperature or self.default_temperature,
            max_tokens=max_tokens or self.default_max_tokens,
        )

        # Extract assistant's reply
        assistant_message = Message(
            role="assistant", content=response.choices[0].message.content or ""
        )

        # Add to session history if session exists
        if session:
            session.add_message(assistant_message)

        return assistant_message

    async def chat_completion_stream(
        self,
        messages: list[Message],
        session: ChatSession | None = None,
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> AsyncIterator[str]:
        """Stream chat completion from OpenAI."""
        # Prepare messages for OpenAI API
        api_messages = [{"role": m.role, "content": m.content} for m in messages]

        # Use session messages if session is provided
        if session:
            api_messages = [{"role": m.role, "content": m.content} for m in session.get_messages()]

        # Call OpenAI API with streaming
        stream = await self.client.chat.completions.create(
            model=model or self.default_model,
            messages=api_messages,
            temperature=temperature or self.default_temperature,
            max_tokens=max_tokens or self.default_max_tokens,
            stream=True,
        )

        # Collect full response for session history
        full_response = ""

        # Stream chunks
        async for chunk in stream:
            if chunk.choices[0].delta.content:
                content = chunk.choices[0].delta.content
                full_response += content
                # Yield Server-Sent Events format
                yield f"data: {json.dumps({'content': content})}\n\n"

        # Add complete response to session history
        if session:
            assistant_message = Message(role="assistant", content=full_response)
            session.add_message(assistant_message)

        # Send done signal
        yield "data: [DONE]\n\n"


# Global service instance
_chatkit_service: ChatKitService | None = None


def get_chatkit_service() -> ChatKitService:
    """Get or create ChatKitService instance."""
    global _chatkit_service
    if _chatkit_service is None:
        _chatkit_service = ChatKitService()
    return _chatkit_service
