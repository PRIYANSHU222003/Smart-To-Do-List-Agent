import datetime
from typing import List, Dict, Optional

# --- Data Structures ---

class Task:
    def __init__(self, description: str, deadline: Optional[datetime.datetime] = None, priority: int = 0, status: str = "pending"):
        self.description = description
        self.deadline = deadline
        self.priority = priority
        self.status = status
        self.sub_tasks: List['Task'] = []

    def __repr__(self):
        # Improved representation for UI
        status_char = '✅' if self.status == 'complete' else '⏳'
        return f"{status_char} (Prio {self.priority}) {self.description}"

# Global list to hold the final tasks
task_list: List[Task] = []

# --- Agent Functions (Mapping to Flowchart Steps) ---

def start_input_task(description: str) -> str:
    """
    START: INPUT TASK (Rectangle)
    Receives a natural language task from a user input string.
    """
    return description

def analyze_task_ai(task_description: str) -> bool:
    # Simulates AI analysis; returns True if task description is long enough to be broken down.
    return len(task_description.split()) > 4 

def break_down_sub_tasks(parent_task_desc: str) -> List[Task]:
    print(f"Breaking down complex task: '{parent_task_desc}'...")
    # Placeholder for actual NLP/AI breakdown logic
    # Simplified breakdown based on common conjunctions
    if 'and' in parent_task_desc:
        parts = parent_task_desc.split('and')
        sub_tasks = [Task(part.strip(), status="pending") for part in parts]
        return sub_tasks
    return [Task(parent_task_desc)]

def add_to_list(task_desc: str):
    print(f"Adding raw task to list: '{task_desc}'")
    raw_task = Task(task_desc, status="pending")
    task_list.append(raw_task)

def prioritize_and_schedule(tasks: List[Task]) -> List[Task]:
    # Simple prioritization: "Urgent" keyword gives high priority
    for task in tasks:
        if "urgent" in task.description.lower():
            task.priority = 1
    return sorted(tasks, key=lambda t: t.priority)

def check_dependencies_deadlines(tasks: List[Task]) -> bool:
    # Placeholder for dependency check
    return False

def mark_task_complete(task_index: int):
    """
    Marks a specific task by its 1-based index as 'complete'.
    """
    try:
        # Adjust from 1-based index (user input) to 0-based index (list index)
        task = task_list[task_index - 1]
        task.status = 'complete'
        print(f"✅ Marked task '{task.description}' as complete.")
    except IndexError:
        print(f"Error: Task index {task_index} is out of range.")
    except ValueError:
        print("Error: Please provide a valid number.")


def display_final_list():
    """
    Presents the current structured, prioritized list to the user.
    """
    print("\n--- CURRENT TO-DO LIST ---")
    if not task_list:
        print("Your list is empty!")
    for i, task in enumerate(task_list, 1):
        print(f"{i}. {task}")
    print("--------------------------")

def process_new_task_flow(user_input_desc: str):
    """Encapsulates the flowchart logic for processing a single new task."""
    input_desc = start_input_task(user_input_desc)
    
    if analyze_task_ai(input_desc):
        # YES branch: complex task
        generated_tasks = break_down_sub_tasks(input_desc)
        scheduled_tasks = prioritize_and_schedule(generated_tasks)
        task_list.extend(scheduled_tasks)
        if check_dependencies_deadlines(task_list):
            pass 
    else:
        # NO branch: simple task
        add_to_list(input_desc)
        if check_dependencies_deadlines(task_list):
            pass

# --- Interactive User Interface ---

def user_interface_loop():
    print("Welcome to the Smart To-Do Agent CLI!")
    print("Commands:")
    print("  'add <description>' : Add a new task (e.g., add finish report by Friday)")
    print("  'done <index>'      : Mark a task as complete (e.g., done 1)")
    print("  'list'              : Display current list")
    print("  'quit'              : Exit the program")

    while True:
        command = input("\nEnter command: ").strip().lower()
        
        if command.startswith("add"):
            description = command[4:].strip()
            if description:
                process_new_task_flow(description)
            else:
                print("Please provide a task description after 'add'.")
        
        elif command.startswith("done"):
            try:
                task_index = int(command[4:].strip())
                mark_task_complete(task_index)
            except ValueError:
                print("Please provide a valid number index after 'done'.")
        
        elif command == "list":
            display_final_list()
            
        elif command == "quit":
            print("Goodbye!")
            break
        else:
            print(f"Unknown command: '{command}'. Type 'list' or 'quit'.")

# --- Main Execution ---

if __name__ == "__main__":
    # Start with a predefined task for demonstration
    process_new_task_flow("Review Q3 financials and send summary to John urgently")
    user_interface_loop()