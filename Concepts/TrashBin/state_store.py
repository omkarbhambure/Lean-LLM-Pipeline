# Handles saing/loading to a JSON file
import json
import os
from model import TrashState

class StateStore:
    def __init__(self, file_path="trash_state.json"):
        self.file_path = file_path

    def load(self) -> TrashState:
        """Loads the state from the JSON file or returns a fresh state."""
        if not os.path.exists(self.file_path):
            return TrashState()
        
        try:
            with open(self.file_path, "r") as f:
                data = json.load(f)
                return TrashState.from_dict(data)
        except (json.JSONDecodeError, IOError):
            return TrashState()

    def store(self, state: TrashState) -> None:
        """Saves the current state to the JSON file."""
        with open(self.file_path, "w") as f:
            json.dump(state.to_dict(), f, indent=2)