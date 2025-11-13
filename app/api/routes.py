"""API routes for ChatKit demo."""

from fastapi import APIRouter, HTTPException, status
from fastapi.responses import StreamingResponse

from app import __version__
from app.config import get_settings
from app.models import (
    ChatRequest,
    ChatResponse,
    HealthResponse,
    SessionCreate,
    SessionResponse,
)
from app.services.chatkit import get_chatkit_service

router = APIRouter()


@router.get("/", response_model=HealthResponse)
async def root() -> HealthResponse:
    """Root endpoint with basic info."""
    settings = get_settings()
    return HealthResponse(status="healthy", environment=settings.environment, version=__version__)


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """Health check endpoint."""
    settings = get_settings()
    return HealthResponse(status="healthy", environment=settings.environment, version=__version__)


@router.post("/sessions", response_model=SessionResponse, status_code=status.HTTP_201_CREATED)
async def create_session(request: SessionCreate) -> SessionResponse:
    """Create a new chat session."""
    service = get_chatkit_service()
    session = service.create_session(
        name=request.name, system_prompt=request.system_prompt or "You are a helpful AI assistant."
    )
    return session.to_response()


@router.get("/sessions", response_model=list[SessionResponse])
async def list_sessions() -> list[SessionResponse]:
    """List all chat sessions."""
    service = get_chatkit_service()
    sessions = service.list_sessions()
    return [session.to_response() for session in sessions]


@router.get("/sessions/{session_id}", response_model=SessionResponse)
async def get_session(session_id: str) -> SessionResponse:
    """Get a specific chat session."""
    service = get_chatkit_service()
    session = service.get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail=f"Session {session_id} not found")
    return session.to_response()


@router.delete("/sessions/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_session(session_id: str) -> None:
    """Delete a chat session."""
    service = get_chatkit_service()
    deleted = service.delete_session(session_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Session {session_id} not found")


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse | StreamingResponse:
    """
    Chat endpoint with optional session support.

    If session_id is provided, conversation history will be maintained.
    If stream=True, returns Server-Sent Events stream.
    """
    service = get_chatkit_service()
    session = None

    # Get or create session if session_id is provided
    if request.session_id:
        session = service.get_session(request.session_id)
        if not session:
            raise HTTPException(status_code=404, detail=f"Session {request.session_id} not found")

        # Add user message to session
        for msg in request.messages:
            if msg.role == "user":
                session.add_message(msg)

    try:
        # Handle streaming response
        if request.stream:

            async def event_generator():
                async for chunk in service.chat_completion_stream(
                    messages=request.messages,
                    session=session,
                    model=request.model,
                    temperature=request.temperature,
                    max_tokens=request.max_tokens,
                ):
                    yield chunk

            return StreamingResponse(event_generator(), media_type="text/event-stream")

        # Handle non-streaming response
        assistant_message = await service.chat_completion(
            messages=request.messages,
            session=session,
            model=request.model,
            temperature=request.temperature,
            max_tokens=request.max_tokens,
        )

        return ChatResponse(
            session_id=session.session_id if session else "one-shot",
            message=assistant_message,
        )

    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Error processing chat request: {str(e)}"
        ) from e
