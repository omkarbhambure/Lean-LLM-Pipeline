from typing import List, Tuple

class TrashBin:
    """
    Concept: Trash
    State: items (List[str])
    Operational Principle: Deleted items can be restored until emptied.
    """

    def __init__(self):
        # State definition derived from Lean
        self.items: List[str] = []

    def delete_item(self, item_name: str) -> None:
        """
        Action: Delete
        
        PRE-CONDITION: 
        - item_name must be a non-empty string.
        
        POST-CONDITION:
        - item_name is added to the front of self.items.
        """
        # TODO: Implement this logic based on the pre/post conditions
        pass

    def restore_item(self, item_name: str) -> bool:
        """
        Action: Restore
        
        POST-CONDITION:
        - If item_name is found in self.items:
            1. Remove the *first* occurrence of item_name from self.items.
            2. Return True.
        - If item_name is NOT found:
            1. Return False.
            2. State remains unchanged.
        """
        # TODO: Implement this logic based on the pre/post conditions
        pass
    
    def empty_trash(self) -> None:
        """
        Action: Empty
        
        POST-CONDITION:
        - self.items becomes empty list [].
        """
        # TODO: Implement this logic
        pass
