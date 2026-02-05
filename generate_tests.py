import os
import sys
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY") # (Using your existing variable name)

if not api_key:
    print("❌ Error: API Key not found.")
    sys.exit(1)

genai.configure(api_key=api_key)

def read_file(filepath):
    with open(filepath, 'r') as f:
        return f.read()

def generate_test_suite(skeleton_code, model_definition):
    print("⚖️  The Judge is reviewing the code...")

    # The System Prompt for Verification
    system_instruction = """
    You are a Generic QA Judge AI. You write rigorous unit tests for High-Assurance Systems.
    
    INPUTS:
    1. SPECIFICATION (Skeleton): Contains the "Truth" (Pre/Post-conditions in Docstrings).
    2. MODEL (model): Defines the Data Class used for the State.
    
    YOUR TASK:
    Write a complete 'unittest' test suite to verify the Model against the Specification.
    
    RULES:
    1. **Identify the Concept:** Look at the Skeleton to find the function names and the State class name.
    2. **Generate Imports:** - `import unittest`
       - `from unittest.mock import patch`
       - Import the State class from `model` (e.g., `from model import TrashState` or `AccountState`).
       - Import the functions from `final_implementation`.
    3. **Mocking Strategy:** - You MUST mock `final_implementation.StateStore`.
       - Inspect the 'MODEL' code provided below to know how to instantiate the State object correctly in your tests (e.g., `TrashState(items=[...])`).
    4. **Coverage:** Verify all Post-Conditions found in the Skeleton docstrings.
    5. Example Pattern to follow:

       @patch("final_implementation.StateStore")
       def test_delete(self, MockStateStore):
           mock_store = MockStateStore.return_value
           mock_store.load.return_value = TrashState(items=["A", "B"])
           delete_item("C")

           # Verify State Transformation
           expected_state = TrashState(items=["C", "A", "B"])
           mock_store.store.assert_called_with(expected_state)
    """

    model = genai.GenerativeModel(
        model_name="gemini-2.5-flash",
        system_instruction=system_instruction
    )

    prompt = f"""
    --- SPECIFICATION (Source of Truth) ---
    {skeleton_code}
    --- MODEL DEFINITION ---
    {model_definition}
    # --- IMPLEMENTATION (Target to Test) ---
    # implementation_code
    """

    response = model.generate_content(prompt)
    
    # Cleaning markdown
    content = response.text
    if content.startswith("```"):
        lines = content.split('\n')
        if lines[0].startswith("```"): lines = lines[1:]
        if lines[-1].startswith("```"): lines = lines[:-1]
        content = "\n".join(lines)
        
    return content

if __name__ == "__main__":
    skeleton_path = "Artifacts/skeleton.py"
    # impl_path = "Artifacts/final_implementation.py"
    test_path = "Artifacts/test_suite.py"
    model_path = "Artifacts/model.py"

    print(f"📂 Reading inputs...")
    skeleton = read_file(skeleton_path)
    # implementation = read_file(impl_path)
    model_dets = read_file(model_path)

    test_code = generate_test_suite(skeleton, model_dets)

    with open(test_path, "w") as f:
        f.write(test_code)
    
    print(f"✅ Test Suite generated: {test_path}")
    print("-" * 30)
    print("Run the tests using: pytest Artifacts/test_suite.py")
