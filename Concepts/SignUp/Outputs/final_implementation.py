from typing import List
from model import Authentication, SignupState
from state_store import StateStore
import os
#import boto3

def signUp(this: Authentication, username: str, password: str, email: str) -> None:
    """
    Action: User Signup
    emits: []
    
    pre: ¬((∃ username' ∈ state.registered. username' = username ∨ ∃ username' ∈ state.confirmed. username' = username))
    
    post: (∃ username' ∈ state.registered. username' = username ∧ ¬(∃ username' ∈ state.confirmed. username' = username))
    """
    stateStore = StateStore()
    state = stateStore.load()
    
    # According to the pre-condition, the username does not exist in either state.registered or state.confirmed.
    # The post-condition requires that after this operation, the username must exist in state.registered
    # and must not exist in state.confirmed.
    
    # To satisfy the post-condition, we add the new username to the list of registered users.
    # The pre-condition guarantees that the username is not already present, so a simple append is sufficient.
    state.registered.append(username)
    
    stateStore.store(state)
    # The function signature indicates a None return, so no explicit return statement is needed.