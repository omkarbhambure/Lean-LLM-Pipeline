from typing import Optional
from state_store import StateStore
from model import AuthState

def register(username: str, password: str) -> bool:
    """
    Action: Register a new user.
    
    pre: True
    
    post: 
      (username ∉ state.users.keys ∧ state'.users = state.users ∪ {(username, password)} ∧ result = True)
      ∨ 
      (username ∈ state.users.keys ∧ state'.users = state.users ∧ result = False)
    """
    stateStore = StateStore()
    state = stateStore.load()
    
    if username not in state.users:
        state.users[username] = password
        result = True
    else:
        result = False
        
    stateStore.store(state)
    return result

def login(username: str, password: str) -> bool:
    """
    Action: Authenticate and create a session.
    
    pre: True
    
    post:
      (state.users[username] == password ∧ state'.active_sessions = state.active_sessions ∪ {username} ∧ result = True)
      ∨
      (state.users[username] != password ∧ state'.active_sessions = state.active_sessions ∧ result = False)
      ∨
      (username ∉ state.users ∧ state'.active_sessions = state.active_sessions ∧ result = False)
    """
    stateStore = StateStore()
    state = stateStore.load()
    
    result = False
    if username in state.users and state.users[username] == password:
        state.active_sessions.add(username)
        result = True
        
    stateStore.store(state)
    return result

def logout(username: str) -> None:
    """
    Action: Destroy session.
    
    pre: True
    
    post: state'.active_sessions = state.active_sessions \ {username}
    """
    stateStore = StateStore()
    state = stateStore.load()
    
    state.active_sessions.discard(username)
    
    stateStore.store(state)

def is_authenticated(username: str) -> bool:
    """
    Action: Check if session exists.
    
    pre: True
    
    post: result = (username ∈ state.active_sessions)
    """
    stateStore = StateStore()
    state = stateStore.load()
    
    result = username in state.active_sessions
    
    return result