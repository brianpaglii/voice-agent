from copy import deepcopy
from typing import Literal
from uuid import UUID, uuid4


class SessionManager:
    def __init__(self) -> None:
        self._sessions: dict[UUID, list[dict[str, str]]] = {}

    def create_session(self) -> UUID:
        session_id = uuid4()
        self._sessions[session_id] = []
        return session_id

    def get_history(self, session_id: UUID) -> list[dict[str, str]]:
        if session_id not in self._sessions:
            raise KeyError("Session not found.")

        return deepcopy(self._sessions[session_id])

    def add_message(
        self,
        session_id: UUID,
        role: Literal["user", "assistant"],
        content: str,
    ) -> None:
        if session_id not in self._sessions:
            raise KeyError("Session not found.")

        if role not in ("user", "assistant"):
            raise ValueError("Invalid message role.")

        if not content.strip():
            raise ValueError("Message cannot be empty.")

        self._sessions[session_id].append(
            {
                "role": role,
                "content": content,
            }
        )

    def clear_session(self, session_id: UUID) -> None:
        if session_id not in self._sessions:
            raise KeyError("Session not found.")

        self._sessions[session_id].clear()
