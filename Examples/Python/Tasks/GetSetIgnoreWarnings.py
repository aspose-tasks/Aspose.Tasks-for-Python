"""Set and read the task's ignore warnings property.

Source: Examples/CSharp/ExTsk.cs, GetSetIgnoreWarnings.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.IGNORE_WARNINGS] = True
    print(f"Ignore Warnings: {task[Tsk.IGNORE_WARNINGS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
