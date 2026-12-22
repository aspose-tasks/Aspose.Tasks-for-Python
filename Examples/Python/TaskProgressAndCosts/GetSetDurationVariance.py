"""Set and read the task's duration variance property.

Source: Examples/CSharp/ExTsk.cs, GetSetDurationVariance.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk, Prj, TimeUnitType


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.WORK_FORMAT] = TimeUnitType.HOUR
    task = project.root_task.children.add("Task")
    task[Tsk.DURATION_VARIANCE] = project.get_work(1)
    print(f"Duration Variance: {task[Tsk.DURATION_VARIANCE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
