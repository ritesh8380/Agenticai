import os
from dotenv import load_dotenv
from google import genai

# Load env
load_dotenv()
client = genai.Client(api_key=os.getenv("GEN_API_KEY")) #Here .env has the secret API cannot be revealed easily thats why this locates the varriable and value

# Read task from file
def read_tasks(filepath):
    with open(filepath, "r") as f:
        return f.read()

# Make a call to Gemini with prompt to categorize our tasks
def summarize_tasks(tasks):
    prompt = f"""You are a smart task planning agent.
Given a list of tasks, categorize them into 3 priority buckets:
- High Priority
- Medium Priority
- Low Priority

Tasks:
{tasks}

Return the response in this format:
High Priority:
- task 1
- task 2
Medium Priority:
- task 1
- task 2
Low Priority:
- task 1
"""
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text

    except Exception as e:
        print(f"API Error: {e}")
        return None

if __name__ == "__main__":
    task_text = read_tasks("tasks.txt")
    summary = summarize_tasks(task_text)
    print("\n Task Summary \n")
    print("-" * 30)
    print(summary)
    print("-" * 30)
    print("\n")