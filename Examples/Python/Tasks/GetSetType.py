"""Set and read the task's type property.

Source: Examples/CSharp/ExTsk.cs, GetSetType.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk, TaskType


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.TYPE] = TaskType.FIXED_DURATION
    print(f"Type: {task[Tsk.TYPE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
