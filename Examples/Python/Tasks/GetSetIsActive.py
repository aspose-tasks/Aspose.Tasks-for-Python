"""Set and read the task's is active property.

Source: Examples/CSharp/ExTsk.cs, GetSetIsActive.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.IS_ACTIVE] = True
    print(f"Is Active: {task[Tsk.IS_ACTIVE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
