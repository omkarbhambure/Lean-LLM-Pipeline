from dataclasses import dataclass, field
from typing import Dict, List

@dataclass
class AuthState:
    # Dictionary mapping username -> password
    users: Dict[str, str] = field(default_factory=dict)
    # List of currently logged-in usernames
    active_sessions: List[str] = field(default_factory=list)

    def to_dict(self):
        return {
            "users": self.users,
            "active_sessions": self.active_sessions
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            users=data.get("users", {}),
            active_sessions=data.get("active_sessions", [])
        )