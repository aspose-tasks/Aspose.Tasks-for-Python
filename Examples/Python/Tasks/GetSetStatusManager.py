"""Set and read the task's status manager property.

Source: Examples/CSharp/ExTsk.cs, GetSetStatusManager.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.STATUS_MANAGER] = "John Smith"
    print(f"Status Manager: {task[Tsk.STATUS_MANAGER]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
