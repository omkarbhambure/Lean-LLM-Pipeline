import unittest
from unittest.mock import patch
from model import TrashState
from final_implementation import delete_item, restore_item, empty_trash

class TestTrashFunctions(unittest.TestCase):

    @patch("final_implementation.StateStore")
    def test_delete_item_empty_state(self, MockStateStore):
        """
        Verify the 'delete_item' function when the trash is initially empty.
        post: state'.items = [item_name] + state.items
        """
        mock_store = MockStateStore.return_value
        # Initial state: empty trash
        mock_store.load.return_value = TrashState(items=[])

        item_to_delete = "report.docx"
        delete_item(item_to_delete)

        # Expected state: the deleted item is now the only item in trash
        expected_state = TrashState(items=["report.docx"])
        mock_store.store.assert_called_once_with(expected_state)

    @patch("final_implementation.StateStore")
    def test_delete_item_existing_state(self, MockStateStore):
        """
        Verify the 'delete_item' function when the trash already contains items.
        post: state'.items = [item_name] + state.items
        """
        mock_store = MockStateStore.return_value
        # Initial state: trash contains existing items
        mock_store.load.return_value = TrashState(items=["photo.jpg", "notes.txt"])

        item_to_delete = "presentation.pptx"
        delete_item(item_to_delete)

        # Expected state: the new item is prepended to the existing items
        expected_state = TrashState(items=["presentation.pptx", "photo.jpg", "notes.txt"])
        mock_store.store.assert_called_once_with(expected_state)

    @patch("final_implementation.StateStore")
    def test_restore_item_present_single_occurrence(self, MockStateStore):
        """
        Verify 'restore_item' when the item is in the trash (single occurrence).
        post: item_name ∈ state.items ∧ state'.items = state.items.remove_first(item_name) ∧ result = True
        """
        mock_store = MockStateStore.return_value
        # Initial state: item is in trash once
        mock_store.load.return_value = TrashState(items=["photo.jpg", "report.docx", "notes.txt"])

        item_to_restore = "report.docx"
        result = restore_item(item_to_restore)

        # Expected state: item removed
        expected_state = TrashState(items=["photo.jpg", "notes.txt"])
        mock_store.store.assert_called_once_with(expected_state)
        self.assertTrue(result)

    @patch("final_implementation.StateStore")
    def test_restore_item_present_multiple_occurrences(self, MockStateStore):
        """
        Verify 'restore_item' when the item is in the trash multiple times, only the first is removed.
        post: item_name ∈ state.items ∧ state'.items = state.items.remove_first(item_name) ∧ result = True
        """
        mock_store = MockStateStore.return_value
        # Initial state: item is in trash multiple times
        mock_store.load.return_value = TrashState(items=["file.txt", "doc.pdf", "file.txt", "image.png"])

        item_to_restore = "file.txt"
        result = restore_item(item_to_restore)

        # Expected state: only the first occurrence of "file.txt" is removed
        expected_state = TrashState(items=["doc.pdf", "file.txt", "image.png"])
        mock_store.store.assert_called_once_with(expected_state)
        self.assertTrue(result)

    @patch("final_implementation.StateStore")
    def test_restore_item_not_present(self, MockStateStore):
        """
        Verify 'restore_item' when the item is NOT in the trash.
        post: item_name ∉ state.items ∧ state'.items = state.items ∧ result = False
        """
        mock_store = MockStateStore.return_value
        # Initial state: item not in trash
        mock_store.load.return_value = TrashState(items=["photo.jpg", "notes.txt"])

        item_to_restore = "nonexistent.file"
        result = restore_item(item_to_restore)

        # Expected state: state remains unchanged
        expected_state = TrashState(items=["photo.jpg", "notes.txt"])
        mock_store.store.assert_called_once_with(expected_state)
        self.assertFalse(result)

    @patch("final_implementation.StateStore")
    def test_restore_item_empty_trash(self, MockStateStore):
        """
        Verify 'restore_item' when trash is empty and item is not present.
        post: item_name ∉ state.items ∧ state'.items = state.items ∧ result = False
        """
        mock_store = MockStateStore.return_value
        # Initial state: empty trash
        mock_store.load.return_value = TrashState(items=[])

        item_to_restore = "nonexistent.file"
        result = restore_item(item_to_restore)

        # Expected state: state remains unchanged (empty)
        expected_state = TrashState(items=[])
        mock_store.store.assert_called_once_with(expected_state)
        self.assertFalse(result)

    @patch("final_implementation.StateStore")
    def test_empty_trash_with_items(self, MockStateStore):
        """
        Verify 'empty_trash' when the trash contains items.
        post: state'.items = []
        """
        mock_store = MockStateStore.return_value
        # Initial state: trash contains items
        mock_store.load.return_value = TrashState(items=["photo.jpg", "report.docx", "notes.txt"])

        empty_trash()

        # Expected state: trash is empty
        expected_state = TrashState(items=[])
        mock_store.store.assert_called_once_with(expected_state)

    @patch("final_implementation.StateStore")
    def test_empty_trash_already_empty(self, MockStateStore):
        """
        Verify 'empty_trash' when the trash is already empty.
        post: state'.items = []
        """
        mock_store = MockStateStore.return_value
        # Initial state: trash is already empty
        mock_store.load.return_value = TrashState(items=[])

        empty_trash()

        # Expected state: trash remains empty
        expected_state = TrashState(items=[])
        mock_store.store.assert_called_once_with(expected_state)
