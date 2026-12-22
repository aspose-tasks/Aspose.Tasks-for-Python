"""Set and read the task's level assignments property.

Source: Examples/CSharp/ExTsk.cs, GetSetLevelAssignments.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.LEVEL_ASSIGNMENTS] = True
    print(f"Level Assignments: {task[Tsk.LEVEL_ASSIGNMENTS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
