import json
import os
from model import SignupState

class StateStore:
    def __init__(self, file_path="signup_state.json"):
        self.file_path = file_path

    def load(self) -> SignupState:
        if not os.path.exists(self.file_path):
            return SignupState()
        try:
            with open(self.file_path, "r") as f:
                data = json.load(f)
                return SignupState.from_dict(data)
        except (json.JSONDecodeError, IOError):
            return SignupState()

    def store(self, state: SignupState) -> None:
        with open(self.file_path, "w") as f:
            json.dump(state.to_dict(), f, indent=2)