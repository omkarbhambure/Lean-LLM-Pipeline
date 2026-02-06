from typing import List
from model import Authentication, SignupState
from state_store import StateStore
import os
import boto3

def signUp(this: Authentication, username: str, password: str, email: str) -> None:
    """
    Action: User Signup
    emits: []
    
    pre: ¬((∃ username' ∈ state.registered. username' = username ∨ ∃ username' ∈ state.confirmed. username' = username))
    
    post: (∃ username' ∈ state.registered. username' = username ∧ ¬(∃ username' ∈ state.confirmed. username' = username))
    """
    stateStore = StateStore()
    state = stateStore.load()
    
    # TODO: Implement.
    
    stateStore.store(state)
    # TODO: Return.