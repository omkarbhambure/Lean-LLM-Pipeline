import os
import sys
from dotenv import load_dotenv
import google.generativeai as genai
import subprocess

# 1. Load Environment Variables
load_dotenv()

# We look for the key you already have. 
# Check your .env file. If you named it OPENAI_API_KEY, change this line below to match.
api_key = os.getenv("OPENAI_API_KEY") 

if not api_key:
    print("❌ Error: API Key not found. Check your .env file.")
    sys.exit(1)

# 2. Configure Google Gemini
genai.configure(api_key=api_key)

def read_file(filepath):
    try:
        with open(filepath, 'r') as f:
            return f.read()
    except FileNotFoundError:
        print(f"❌ Error: File {filepath} not found.")
        sys.exit(1)

def fill_implementation(skeleton_code):
    print("⏳ Sending Skeleton Code to LLM (Gemini)...")

    # The System Prompt enforces the "Soft Compiler" behavior
    system_instruction = """
    You are an AI Implementation Engine for a Formal Methods pipeline.
    
    INPUT:
    You will receive a Python file that serves as a rigid specification.
    It contains Class definitions and Method signatures that MUST NOT change.
    It contains DOCSTRINGS describing strict Pre-conditions and Post-conditions.
    
    YOUR TASK:
    1. Read the Docstrings as absolute truth.
    2. Replace 'pass' and 'TODO' with working Python logic.
    3. Do NOT add new methods. Do NOT change class names.
    4. Ensure your implementation satisfies the specific Post-conditions listed.
    
    OUTPUT:
    Return ONLY the executable Python code. Do not wrap in markdown blocks like ```python.
    """

    # Using Gemini 1.5 Flash (Fast & Cheap) or Pro
    model = genai.GenerativeModel(
        model_name="gemini-2.5-flash",
        system_instruction=system_instruction
    )

    response = model.generate_content(f"Here is the Skeleton:\n\n{skeleton_code}")
    
    # Clean up response if the LLM is chatty
    content = response.text
    if content.startswith("```"):
        lines = content.split('\n')
        if lines[0].startswith("```"): lines = lines[1:]
        if lines[-1].startswith("```"): lines = lines[:-1]
        content = "\n".join(lines)
        
    return content

if __name__ == "__main__":
    # Define Inputs/Outputs
    skeleton_path = "Artifacts/skeleton.py"
    output_path = "Artifacts/final_implementation.py"

    # Run the Pipeline
    print(f"📂 Reading Skeleton: {skeleton_path}")
    skeleton_content = read_file(skeleton_path)

    try:
        final_code = fill_implementation(skeleton_content)
        
        # Save Output
        with open(output_path, "w") as f:
            f.write(final_code)
        
        print(f"✅ Success! Generated code saved to: {output_path}")
        print("-" * 30)
        print("Run 'python Artifacts/final_implementation.py' to test the generated logic.")
        
        print("\n🔗 Triggering Test Generation...")
        subprocess.run(["python", "generate_tests.py"])
    
        # --- NEW: Run the Tests ---
        print("\n🚀 Running Tests...")
        try:
            # We need to make sure Artifacts is in the python path
            result = subprocess.run(
                ["pytest", "Artifacts/test_suite.py"], 
                check=False, # Don't crash script if tests fail
                env={**os.environ, "PYTHONPATH": os.getcwd()} 
            )
            if result.returncode == 0:
                print("\n🟢 VERIFICATION PASSED: Code matches Spec.")
            else:
                print("\n🔴 VERIFICATION FAILED: Logic does not meet Spec.")
        except FileNotFoundError:
            print("❌ Error: 'pytest' not installed. Run 'pip install pytest'.")
        
    except Exception as e:
        print(f"❌ API Error: {e}")