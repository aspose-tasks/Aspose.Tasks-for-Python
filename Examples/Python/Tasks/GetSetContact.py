"""Set and read the task's contact property.

Source: Examples/CSharp/ExTsk.cs, GetSetContact.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.CONTACT] = "John Smith"
    print(f"Contact: {task[Tsk.CONTACT]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
