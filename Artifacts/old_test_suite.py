import pytest
from typing import List

# Assuming the TrashBin class is in a file named 'trash_bin.py' or similar,
# for this exercise, we'll place the class definition directly here
# to make the test file self-contained.
# In a real project, you would usually do:
# from your_module import TrashBin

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
        self.items.insert(0, item_name)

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
        if item_name in self.items:
            self.items.remove(item_name)
            return True
        else:
            return False
    
    def empty_trash(self) -> None:
        """
        Action: Empty
        
        POST-CONDITION:
        - self.items becomes empty list [].
        """
        self.items = []

# --- Pytest Test Suite ---

@pytest.fixture
def trash_bin() -> TrashBin:
    """Provides a fresh TrashBin instance for each test."""
    return TrashBin()

def test_trash_bin_initial_state(trash_bin: TrashBin):
    """Verifies the initial state of a new TrashBin instance."""
    assert trash_bin.items == []

# Tests for delete_item
def test_delete_item_adds_to_front(trash_bin: TrashBin):
    """
    Verifies the POST-CONDITION: item_name is added to the front of self.items.
    """
    trash_bin.delete_item("document.txt")
    assert trash_bin.items == ["document.txt"]

    trash_bin.delete_item("image.jpg")
    # New item should be at the front
    assert trash_bin.items == ["image.jpg", "document.txt"]

def test_delete_item_handles_multiple_deletions_correctly(trash_bin: TrashBin):
    """
    Verifies the POST-CONDITION for multiple deletions, checking order.
    """
    trash_bin.delete_item("file_a.txt")
    trash_bin.delete_item("file_b.txt")
    trash_bin.delete_item("file_c.txt")
    assert trash_bin.items == ["file_c.txt", "file_b.txt", "file_a.txt"]

# The PRE-CONDITION for delete_item "item_name must be a non-empty string"
# implies the caller is responsible for providing valid input.
# The current implementation does not explicitly raise an error for empty strings,
# and the POST-CONDITION doesn't specify behavior for invalid input.
# Thus, we focus on testing valid inputs as per the POST-CONDITION.

# Tests for restore_item
def test_restore_item_removes_first_occurrence_and_returns_true(trash_bin: TrashBin):
    """
    Verifies the POST-CONDITION: If item_name is found, remove the *first* occurrence and return True.
    """
    trash_bin.delete_item("report.pdf")
    trash_bin.delete_item("photo.png")
    trash_bin.delete_item("report.pdf") # Duplicate
    trash_bin.delete_item("notes.txt")
    
    # Current state: ["notes.txt", "report.pdf", "photo.png", "report.pdf"]

    restored = trash_bin.restore_item("report.pdf")
    assert restored is True
    # Only the first 'report.pdf' should be removed
    assert trash_bin.items == ["notes.txt", "photo.png", "report.pdf"]

def test_restore_item_not_found_returns_false_and_state_unchanged(trash_bin: TrashBin):
    """
    Verifies the POST-CONDITION: If item_name is NOT found, return False and state remains unchanged.
    """
    trash_bin.delete_item("item1")
    trash_bin.delete_item("item2")
    
    initial_items = list(trash_bin.items) # Take a copy
    
    restored = trash_bin.restore_item("non_existent_item")
    assert restored is False
    # State must be unchanged
    assert trash_bin.items == initial_items
    assert trash_bin.items == ["item2", "item1"]

def test_restore_item_from_empty_bin_returns_false(trash_bin: TrashBin):
    """
    Verifies the POST-CONDITION for an empty bin: If item_name is NOT found, return False.
    """
    assert trash_bin.items == []
    
    restored = trash_bin.restore_item("any_item")
    assert restored is False
    assert trash_bin.items == [] # State remains unchanged

# Tests for empty_trash
def test_empty_trash_clears_all_items(trash_bin: TrashBin):
    """
    Verifies the POST-CONDITION: self.items becomes empty list [].
    """
    trash_bin.delete_item("file1")
    trash_bin.delete_item("file2")
    assert trash_bin.items == ["file2", "file1"]

    trash_bin.empty_trash()
    assert trash_bin.items == []

def test_empty_trash_on_already_empty_bin(trash_bin: TrashBin):
    """
    Verifies that calling empty_trash on an already empty bin still results in an empty list.
    """
    assert trash_bin.items == []

    trash_bin.empty_trash()
    assert trash_bin.items == []
