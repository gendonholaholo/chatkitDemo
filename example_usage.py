"""Example usage of the ChatKit Demo API."""

import asyncio
import json

import httpx


async def main():
    """Demonstrate API usage."""
    base_url = "http://localhost:8000/api/v1"

    async with httpx.AsyncClient() as client:
        # 1. Health check
        print("1. Checking API health...")
        response = await client.get(f"{base_url}/health")
        print(f"   Status: {response.json()}\n")

        # 2. Create a session
        print("2. Creating a chat session...")
        response = await client.post(
            f"{base_url}/sessions",
            json={
                "name": "Example Session",
                "system_prompt": "You are a helpful AI assistant specialized in Python programming.",
            },
        )
        session = response.json()
        session_id = session["session_id"]
        print(f"   Created session: {session_id}")
        print(f"   Session name: {session['name']}\n")

        # 3. Send a message (non-streaming)
        print("3. Sending a non-streaming message...")
        response = await client.post(
            f"{base_url}/chat",
            json={
                "session_id": session_id,
                "messages": [{"role": "user", "content": "What is FastAPI?"}],
                "stream": False,
            },
        )
        chat_response = response.json()
        print(f"   Response: {chat_response['message']['content'][:100]}...\n")

        # 4. Send another message (maintains context)
        print("4. Sending follow-up message (context maintained)...")
        response = await client.post(
            f"{base_url}/chat",
            json={
                "session_id": session_id,
                "messages": [{"role": "user", "content": "Can you give me a simple code example?"}],
                "stream": False,
            },
        )
        chat_response = response.json()
        print(f"   Response: {chat_response['message']['content'][:150]}...\n")

        # 5. Streaming example
        print("5. Sending streaming message...")
        print("   Streaming response: ", end="", flush=True)

        async with client.stream(
            "POST",
            f"{base_url}/chat",
            json={
                "session_id": session_id,
                "messages": [{"role": "user", "content": "Tell me a short joke about Python"}],
                "stream": True,
            },
        ) as response:
            async for line in response.aiter_lines():
                if line.startswith("data: "):
                    data = line[6:]
                    if data == "[DONE]":
                        break
                    try:
                        chunk = json.loads(data)
                        print(chunk.get("content", ""), end="", flush=True)
                    except json.JSONDecodeError:
                        pass
        print("\n")

        # 6. List all sessions
        print("6. Listing all sessions...")
        response = await client.get(f"{base_url}/sessions")
        sessions = response.json()
        print(f"   Total sessions: {len(sessions)}")
        for s in sessions:
            print(f"   - {s['name']} ({s['session_id'][:8]}...) - {s['message_count']} messages")
        print()

        # 7. Get session details
        print("7. Getting session details...")
        response = await client.get(f"{base_url}/sessions/{session_id}")
        session_details = response.json()
        print(f"   Session: {session_details['name']}")
        print(f"   Messages: {session_details['message_count']}")
        print(f"   Created: {session_details['created_at']}\n")

        # 8. One-shot chat (without session)
        print("8. One-shot chat (no session)...")
        response = await client.post(
            f"{base_url}/chat",
            json={
                "messages": [{"role": "user", "content": "What's 2+2?"}],
                "stream": False,
            },
        )
        chat_response = response.json()
        print(f"   Response: {chat_response['message']['content']}\n")

        # 9. Delete session
        print(f"9. Deleting session {session_id[:8]}...")
        response = await client.delete(f"{base_url}/sessions/{session_id}")
        print(f"   Deleted successfully (Status: {response.status_code})\n")

        print("All examples completed successfully!")


if __name__ == "__main__":
    print("ChatKit Demo API - Example Usage")
    print("=" * 50)
    print("Make sure the API is running at http://localhost:8000\n")

    try:
        asyncio.run(main())
    except httpx.ConnectError:
        print("ERROR: Could not connect to API at http://localhost:8000")
        print("   Make sure the API is running with: docker-compose up")
    except Exception as e:
        print(f"ERROR: {e}")
