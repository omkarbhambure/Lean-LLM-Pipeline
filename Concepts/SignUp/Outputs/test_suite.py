import unittest
from unittest.mock import patch
from model import Authentication, SignupState
# Assuming final_implementation is the name of the file where the signUp function resides
from final_implementation import signUp

class TestSignUp(unittest.TestCase):

    @patch("final_implementation.StateStore")
    def test_signup_successful_empty_state(self, MockStateStore):
        """
        Verifies a successful signup when the state is initially empty.
        Ensures the new username is added to 'registered' and not 'confirmed'.
        Covers the post-condition: (∃ username' ∈ state.registered. username' = username ∧ ¬(∃ username' ∈ state.confirmed. username' = username))
        """
        # Arrange
        mock_store = MockStateStore.return_value
        initial_state = SignupState(registered=[], confirmed=[])
        mock_store.load.return_value = initial_state

        username = "newuser"
        password = "password123"
        email = "newuser@example.com"
        
        # Act
        # The 'this' parameter is a dummy Authentication instance, as per the spec.
        signUp(Authentication(), username, password, email)

        # Assert
        # Post-condition verification:
        # 1. New username is in registered.
        # 2. New username is NOT in confirmed.
        # 3. Existing elements in lists are preserved (trivial here as lists are empty).
        expected_state = SignupState(registered=["newuser"], confirmed=[])
        mock_store.store.assert_called_once_with(expected_state)

    @patch("final_implementation.StateStore")
    def test_signup_successful_with_existing_users(self, MockStateStore):
        """
        Verifies a successful signup when there are existing registered and confirmed users,
        but the new username is unique.
        Ensures the new username is added to 'registered' while preserving other users.
        Covers the post-condition: (∃ username' ∈ state.registered. username' = username ∧ ¬(∃ username' ∈ state.confirmed. username' = username))
        """
        # Arrange
        mock_store = MockStateStore.return_value
        initial_state = SignupState(registered=["user1", "user2"], confirmed=["admin_user"])
        mock_store.load.return_value = initial_state

        username = "anotheruser"
        password = "securepassword"
        email = "anotheruser@example.com"
        
        # Act
        signUp(Authentication(), username, password, email)

        # Assert
        # Post-condition verification:
        # 1. New username is in registered.
        # 2. New username is NOT in confirmed.
        # 3. Existing elements in lists are preserved.
        expected_state = SignupState(registered=["user1", "user2", "anotheruser"], confirmed=["admin_user"])
        mock_store.store.assert_called_once_with(expected_state)

    @patch("final_implementation.StateStore")
    def test_signup_fails_username_already_registered(self, MockStateStore):
        """
        Verifies that signup fails (raises an error) if the username is already in the 'registered' list.
        Covers the pre-condition: ¬((∃ username' ∈ state.registered. username' = username ...))
        Ensures the state is not modified if the pre-condition is violated.
        """
        # Arrange
        mock_store = MockStateStore.return_value
        # Username "existinguser" is already in registered list
        initial_state = SignupState(registered=["existinguser", "other_reg"], confirmed=["admin"])
        mock_store.load.return_value = initial_state

        username = "existinguser" # Attempt to sign up with an already registered username
        password = "password123"
        email = "existinguser@example.com"
        
        # Act & Assert
        # The pre-condition dictates that this action should not proceed.
        # We expect a ValueError (or similar application-specific exception) if the pre-condition is violated.
        with self.assertRaises(ValueError, msg="Expected ValueError for already registered username"):
            signUp(Authentication(), username, password, email)

        # Assert that the state was NOT modified or stored
        mock_store.store.assert_not_called()

    @patch("final_implementation.StateStore")
    def test_signup_fails_username_already_confirmed(self, MockStateStore):
        """
        Verifies that signup fails (raises an error) if the username is already in the 'confirmed' list.
        Covers the pre-condition: ¬((... ∨ ∃ username' ∈ state.confirmed. username' = username))
        Ensures the state is not modified if the pre-condition is violated.
        """
        # Arrange
        mock_store = MockStateStore.return_value
        # Username "confirmeduser" is already in confirmed list
        initial_state = SignupState(registered=["pending_user"], confirmed=["confirmeduser", "other_conf"])
        mock_store.load.return_value = initial_state

        username = "confirmeduser" # Attempt to sign up with an already confirmed username
        password = "password123"
        email = "confirmeduser@example.com"
        
        # Act & Assert
        # The pre-condition dictates that this action should not proceed.
        # We expect a ValueError (or similar application-specific exception) if the pre-condition is violated.
        with self.assertRaises(ValueError, msg="Expected ValueError for already confirmed username"):
            signUp(Authentication(), username, password, email)

        # Assert that the state was NOT modified or stored
        mock_store.store.assert_not_called()
