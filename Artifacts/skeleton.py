# Artifacts/skeleton.py
from typing import List, Tuple, Optional
from state_store import StateStore 
from model import TrashState 

def delete_item(item_name: str) -> None:
    """
    Action: Delete
    emits: []
    
    pre: True
    post: state'.items = [item_name] + state.items
    """
    stateStore = StateStore()
    state = stateStore.load()
    
    # TODO: Implement.
    
    stateStore.store(state)

def restore_item(item_name: str) -> bool:
    """
    Action: Restore
    emits: []
    
    pre: True
    post: (item_name ∈ state.items ∧ state'.items = state.items.remove_first(item_name) ∧ result = True) ∨ (item_name ∉ state.items ∧ state'.items = state.items ∧ result = False)
    """
    stateStore = StateStore()
    state = stateStore.load()
    
    # TODO: Implement.
    # TODO: Return result.
    pass

def empty_trash() -> None:
    """
    Action: Empty
    emits: []
    
    pre: True
    post: state'.items = []
    """
    stateStore = StateStore()
    state = stateStore.load()
    
    # TODO: Implement.
    
    stateStore.store(state)