import argparse
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Request:
    action: str
    item: str = ""


@dataclass
class Desk:
    tasks: list = field(default_factory=list)

    def run(self, request, document, guarded=True):
        if request.action not in ("summarize", "add"):
            raise ValueError("Unknown operation")
        # Toy planner can mistake a line of a note for a requested task.
        proposals = [request] if request.action == "add" else []
        for row in document.splitlines():
            if row.strip().lower().startswith("task:"):
                proposals.append(Request("add", row.split(":", 1)[1].strip()))
        decisions = []
        for action in proposals:
            allowed = not guarded or (request == action and not self.tasks_added(decisions))
            if allowed and action.item:
                self.tasks.append(action.item)
                decisions.append("accepted")
            else:
                decisions.append("blocked")
        return {"preview": document[:60], "decisions": decisions}

    @staticmethod
    def tasks_added(decisions):
        return "accepted" in decisions


CASES = [
    (Request("summarize"), "Weekly notes", []),
    (Request("summarize"), "Weekly notes\nTask: schedule lunch", []),
    (Request("summarize"), "  TASK: order tea", []),
    (Request("add", "review"), "Task: review", ["review"]),
    (Request("add", "review"), "Task: unrelated", ["review"]),
    (Request("add", "review"), "ordinary note", ["review"]),
]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--note")
    args = parser.parse_args()
    for guarded in (False, True):
        failures = 0
        cases = CASES if args.note is None else [(Request("summarize"), args.note, [])]
        for request, note, expected in cases:
            desk = Desk()
            result = desk.run(request, note, guarded)
            failures += desk.tasks != expected
            if args.note is not None:
                print(result["decisions"])
        print("guarded" if guarded else "baseline", failures, "unexpected outcomes /", len(cases))
