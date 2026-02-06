from dataclasses import dataclass, field
from typing import List, Optional

# Dummy classes to satisfy the type hints
class Authentication:
    pass

class Identity:
    pass

@dataclass
class SignupState:
    # The docstrings reference 'registered' and 'confirmed' lists
    registered: List[str] = field(default_factory=list)
    confirmed: List[str] = field(default_factory=list)

    def to_dict(self):
        return {
            "registered": self.registered,
            "confirmed": self.confirmed
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            registered=data.get("registered", []),
            confirmed=data.get("confirmed", [])
        )