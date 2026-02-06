import json
import os
from model import AuthState

class StateStore:
    def __init__(self, file_path="auth_state.json"):
        self.file_path = file_path

    def load(self) -> AuthState:
        if not os.path.exists(self.file_path):
            return AuthState()
        try:
            with open(self.file_path, "r") as f:
                data = json.load(f)
                return AuthState.from_dict(data)
        except (json.JSONDecodeError, IOError):
            return AuthState()

    def store(self, state: AuthState) -> None:
        with open(self.file_path, "w") as f:
            json.dump(state.to_dict(), f, indent=2)