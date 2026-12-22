"""Read a task hash code before and after renaming.

Source: Examples/CSharp/ExTask.cs, TaskGetHashCodeTest.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart:TaskGetHashCode
    project = Project()
    task = project.root_task.children.add("Task")
    print(f"Hash code of the task: {hash(task)}")
    task[Tsk.NAME] = "Task 1"
    print(f"Hash code of the task: {hash(task)}")
    # ExEnd:TaskGetHashCodeTest


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
