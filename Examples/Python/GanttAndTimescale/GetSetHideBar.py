"""Set and read the task's hide bar property.

Source: Examples/CSharp/ExTsk.cs, GetSetHideBar.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.HIDE_BAR] = True
    print(f"Hide Bar: {task[Tsk.HIDE_BAR]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
