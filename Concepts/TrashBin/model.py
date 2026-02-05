# Shape of Data
from dataclasses import dataclass, field
from typing import List

@dataclass
class TrashState:
    # We use a default factory so new states always start with an empty list
    items: List[str] = field(default_factory=list)

    def to_dict(self):
        return {"items": self.items}

    @classmethod
    def from_dict(cls, data: dict):
        return cls(items=data.get("items", []))