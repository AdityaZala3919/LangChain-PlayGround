import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def load_prompt(path):
    with open(path) as f:
        return f.read()

def run_planner(task_input):
    system_prompt = load_prompt("prompts/planner.txt")

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": task_input}
        ],
        temperature=0
    )

    return response.choices[0].message.content