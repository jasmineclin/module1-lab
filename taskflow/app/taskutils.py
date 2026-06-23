class InvalidTaskError(ValueError):
    """Raised when a task record is missing required fields."""

def parse_task(record: dict) -> dict:
    """Normalize a raw task record; raise InvalidTaskError on bad input."""
    title = record.get("title", "").strip()
    if not title:
        raise InvalidTaskError("Task 'title' is required")
    priority = record.get("priority", "medium").strip().lower()
    if priority not in {"low", "medium", "high"}:            priority = "medium"
    return {"title": title, "priority": priority, "done": False}

def priority_score(priority: str) -> int:
    """Return a numeric weight for sorting tasks by priority."""
    weights = {"low": 1, "medium": 2, "high": 3}
    return weights.get(priority, 0)

def sort_tasks(tasks: list[dict]) -> list[dict]:
    """Return tasks ordered by priority, highest first."""
    return sorted(tasks, key=lambda t: priority_score(t["priority"]), reverse=True)

class Task:
    def __init__(self, title: str, priority: str = "medium"):
        self.title = title
        self.priority = priority
        self.done = False

    def complete(self) -> None:
        self.done = True

    def __repr__(self) -> str:
        return f"Task(title={self.title!r}, priority={self.priority!r}, done={self.done})"

if __name__ == "__main__":
    tasks = [
    {"title": "Deploy API",    "priority": "high", "done": False},
    {"title": "Write docs",    "priority": "low",  "done": False},
    {"title": "Fix login bug", "priority": "high", "done": True},
    {"title": "Update readme", "priority": "low",  "done": False},
]
    

    print("-----------TASK 1-----------")
    # Test valid task
    valid = parse_task({"title": "  Ship release  ", "priority": "HIGH"})
    print(f"Valid: {valid}")
    
    # Test missing title
    try:
        parse_task({"priority": "medium"})
    except InvalidTaskError as e:
        print(f"InvalidTaskErrpr: {e}")

    print("-----------TASK 2-----------")

    score = []
    for task in tasks:
        priority = priority_score(task["priority"])
        score.append(task)
        print(f"Task: {task['title']}, Priority: {priority}")

    sorted_tasks = sort_tasks(score)
    print("-----------TASK 3-----------")
    for task in sorted_tasks:
        print(f"Task: {task['title']}, Priority: {task['priority']}")

    

    