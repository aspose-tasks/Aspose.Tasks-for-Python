"""Set and read the task's start variance property.

Source: Examples/CSharp/ExTsk.cs, GetSetStartVariance.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk, TimeUnitType


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.START_VARIANCE] = project.get_duration(1, TimeUnitType.HOUR)
    print(f"Start Variance: {task[Tsk.START_VARIANCE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
