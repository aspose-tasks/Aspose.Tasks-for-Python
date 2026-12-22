"""Convert task durations into several time units.

Source: Examples/CSharp/ExDuration.cs, CalculateTaskDurations.
"""
from pathlib import Path
from aspose.tasks import Project, TimeUnitType, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:CalculateTaskDurations
    project = Project(data_dir / "TaskDurations.mpp")
    task = project.root_task.children.get_by_id(1)
    duration = task[Tsk.DURATION]

    for label, unit in (
        ("Mins", TimeUnitType.MINUTE), ("Days", TimeUnitType.DAY),
        ("Hours", TimeUnitType.HOUR), ("Weeks", TimeUnitType.WEEK),
        ("Months", TimeUnitType.MONTH),
    ):
        print(f"Duration in {label}: {duration.convert(unit).to_double()}")
    # ExEnd:CalculateTaskDurations


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
