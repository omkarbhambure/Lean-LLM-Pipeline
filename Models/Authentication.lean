namespace Concept

-- Concept: Authentication
-- Purpose: Verify identity and manage sessions.

structure AuthState where
  users : List (String × String) -- Mapping: Username -> Password
  sessions : List String         -- List of Usernames currently logged in

-- Action: Register
-- Principle: A new identity can be created if it doesn't already exist.
def register (s : AuthState) (u : String) (p : String) : AuthState :=
  if s.users.any (fun (k, _) => k == u) then
    s -- No change if user exists
  else
    { s with users := (u, p) :: s.users }

-- Action: Login
-- Principle: A session is granted only if credentials match.
def login (s : AuthState) (u : String) (p : String) : AuthState :=
  if s.users.contains (u, p) then
    { s with sessions := u :: s.sessions }
  else
    s

-- Action: Logout
-- Principle: Destroys the session.
def logout (s : AuthState) (u : String) : AuthState :=
  { s with sessions := s.sessions.filter (fun x => x != u) }

end Concept