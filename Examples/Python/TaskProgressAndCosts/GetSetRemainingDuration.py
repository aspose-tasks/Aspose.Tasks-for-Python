"""Set and read the task's remaining duration property.

Source: Examples/CSharp/ExTsk.cs, GetSetRemainingDuration.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk, TimeUnitType


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.REMAINING_DURATION] = project.get_duration(1, TimeUnitType.HOUR)
    print(f"Remaining Duration: {task[Tsk.REMAINING_DURATION]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
