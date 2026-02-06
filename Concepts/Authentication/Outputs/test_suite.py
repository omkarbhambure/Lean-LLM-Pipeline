import unittest
from unittest.mock import patch
from model import AuthState
from final_implementation import register, login, logout, is_authenticated

class TestAuthSystem(unittest.TestCase):

    @patch("final_implementation.StateStore")
    def test_register_new_user(self, MockStateStore):
        """
        Verifies Post-Condition 1 for register:
        (username ∉ state.users.keys ∧ state'.users = state.users ∪ {(username, password)} ∧ result = True)
        """
        mock_store = MockStateStore.return_value
        initial_state = AuthState(users={}, active_sessions=[])
        mock_store.load.return_value = initial_state

        result = register("newuser", "securepass")

        # Verify state transformation
        expected_state = AuthState(users={"newuser": "securepass"}, active_sessions=[])
        mock_store.store.assert_called_once_with(expected_state)
        # Verify result
        self.assertTrue(result)

    @patch("final_implementation.StateStore")
    def test_register_existing_user(self, MockStateStore):
        """
        Verifies Post-Condition 2 for register:
        (username ∈ state.users.keys ∧ state'.users = state.users ∧ result = False)
        """
        mock_store = MockStateStore.return_value
        initial_state = AuthState(users={"existinguser": "oldpass"}, active_sessions=[])
        mock_store.load.return_value = initial_state

        result = register("existinguser", "newpass")

        # Verify state transformation (no change)
        mock_store.store.assert_called_once_with(initial_state) # State should remain unchanged
        # Verify result
        self.assertFalse(result)

    @patch("final_implementation.StateStore")
    def test_login_correct_credentials(self, MockStateStore):
        """
        Verifies Post-Condition 1 for login:
        (state.users[username] == password ∧ state'.active_sessions = state.active_sessions ∪ {username} ∧ result = True)
        """
        mock_store = MockStateStore.return_value
        initial_state = AuthState(users={"user1": "pass1", "user2": "pass2"}, active_sessions=[])
        mock_store.load.return_value = initial_state

        result = login("user1", "pass1")

        # Verify state transformation
        expected_state = AuthState(users={"user1": "pass1", "user2": "pass2"}, active_sessions=["user1"])
        mock_store.store.assert_called_once_with(expected_state)
        # Verify result
        self.assertTrue(result)

    @patch("final_implementation.StateStore")
    def test_login_correct_credentials_already_logged_in(self, MockStateStore):
        """
        Verifies idempotency of Post-Condition 1 for login when user is already logged in.
        (state.users[username] == password ∧ state'.active_sessions = state.active_sessions ∪ {username} ∧ result = True)
        The set union operation should not add duplicates.
        """
        mock_store = MockStateStore.return_value
        initial_state = AuthState(users={"user1": "pass1"}, active_sessions=["user1"])
        mock_store.load.return_value = initial_state

        result = login("user1", "pass1")

        # Verify state transformation (should remain unchanged as user is already in session)
        expected_state = AuthState(users={"user1": "pass1"}, active_sessions=["user1"])
        mock_store.store.assert_called_once_with(expected_state)
        # Verify result
        self.assertTrue(result)

    @patch("final_implementation.StateStore")
    def test_login_incorrect_password(self, MockStateStore):
        """
        Verifies Post-Condition 2 for login:
        (state.users[username] != password ∧ state'.active_sessions = state.active_sessions ∧ result = False)
        """
        mock_store = MockStateStore.return_value
        initial_state = AuthState(users={"user1": "pass1"}, active_sessions=[])
        mock_store.load.return_value = initial_state

        result = login("user1", "wrongpass")

        # Verify state transformation (no change)
        mock_store.store.assert_called_once_with(initial_state)
        # Verify result
        self.assertFalse(result)

    @patch("final_implementation.StateStore")
    def test_login_non_existent_user(self, MockStateStore):
        """
        Verifies Post-Condition 3 for login:
        (username ∉ state.users ∧ state'.active_sessions = state.active_sessions ∧ result = False)
        """
        mock_store = MockStateStore.return_value
        initial_state = AuthState(users={"user1": "pass1"}, active_sessions=[])
        mock_store.load.return_value = initial_state

        result = login("nonexistent", "anypass")

        # Verify state transformation (no change)
        mock_store.store.assert_called_once_with(initial_state)
        # Verify result
        self.assertFalse(result)

    @patch("final_implementation.StateStore")
    def test_logout_active_user(self, MockStateStore):
        """
        Verifies Post-Condition for logout:
        state'.active_sessions = state.active_sessions \ {username}
        """
        mock_store = MockStateStore.return_value
        initial_state = AuthState(users={}, active_sessions=["user1", "user2"])
        mock_store.load.return_value = initial_state

        logout("user1")

        # Verify state transformation
        expected_state = AuthState(users={}, active_sessions=["user2"])
        mock_store.store.assert_called_once_with(expected_state)

    @patch("final_implementation.StateStore")
    def test_logout_non_active_user(self, MockStateStore):
        """
        Verifies Post-Condition for logout when the user is not in active sessions
        (should result in no change to active_sessions).
        state'.active_sessions = state.active_sessions \ {username}
        """
        mock_store = MockStateStore.return_value
        initial_state = AuthState(users={}, active_sessions=["user1"])
        mock_store.load.return_value = initial_state

        logout("user3")

        # Verify state transformation (no change)
        expected_state = AuthState(users={}, active_sessions=["user1"])
        mock_store.store.assert_called_once_with(expected_state)

    @patch("final_implementation.StateStore")
    def test_is_authenticated_user_is_active(self, MockStateStore):
        """
        Verifies Post-Condition for is_authenticated:
        result = (username ∈ state.active_sessions)
        """
        mock_store = MockStateStore.return_value
        initial_state = AuthState(users={}, active_sessions=["user1", "user2"])
        mock_store.load.return_value = initial_state

        result = is_authenticated("user1")

        # Verify result
        self.assertTrue(result)
        # Verify no state change
        mock_store.store.assert_not_called()

    @patch("final_implementation.StateStore")
    def test_is_authenticated_user_is_not_active(self, MockStateStore):
        """
        Verifies Post-Condition for is_authenticated:
        result = (username ∈ state.active_sessions)
        """
        mock_store = MockStateStore.return_value
        initial_state = AuthState(users={}, active_sessions=["user1"])
        mock_store.load.return_value = initial_state

        result = is_authenticated("user3")

        # Verify result
        self.assertFalse(result)
        # Verify no state change
        mock_store.store.assert_not_called()

    @patch("final_implementation.StateStore")
    def test_is_authenticated_empty_sessions(self, MockStateStore):
        """
        Verifies Post-Condition for is_authenticated with an empty active_sessions list:
        result = (username ∈ state.active_sessions)
        """
        mock_store = MockStateStore.return_value
        initial_state = AuthState(users={}, active_sessions=[])
        mock_store.load.return_value = initial_state

        result = is_authenticated("user1")

        # Verify result
        self.assertFalse(result)
        # Verify no state change
        mock_store.store.assert_not_called()

if __name__ == "__main__":
    unittest.main()