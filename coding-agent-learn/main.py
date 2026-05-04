import argparse

from agent import run_planner
import json

parser = argparse.ArgumentParser()
parser.add_argument("task", help="Task description")
parser.add_argument("--execute", action="store_true", help="Execute the task")
args = parser.parse_args()

task_input = args.task
if task_input.endswith(".txt"):
    with open(task_input) as f:
        task_input = f.read().strip()

print("=== AI Planner ===")
print(f"Task: {task_input}")
print("="*18)
print(f"Execution mode: {'ON' if args.execute else 'OFF'}")

plan = run_planner(task_input)
print("=== Generated Plan ===")
try:
    todos = json.loads(plan)
    for todo in todos:
        print(f"{todo['id']}. {todo['task']}")
except:
    print(plan)
print("Plan generated successfully!")

"""
alias ai-planner="python ./langchain/deepagents/p1/main.py"

ai_planner/
├── main.py              # CLI entry
├── agent.py             # Main planner agent
├── subagents/
│   ├── backend.py
│   ├── frontend.py
├── prompts/
│   ├── planner.txt
│   ├── backend.txt
│   ├── frontend.txt
├── tools/
│   ├── file_tools.py
│   ├── todo_tool.py
├── utils/
│   ├── summarizer.py
│   ├── context.py
"""