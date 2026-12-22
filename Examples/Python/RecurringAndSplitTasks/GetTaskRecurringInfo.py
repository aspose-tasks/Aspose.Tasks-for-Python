"""Read task recurrence information.

Source: Examples/CSharp/ExTask.cs, GetTaskRecurringInfo.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "TestRecurringTask2016.mpp")
    task = project.root_task.children.get_by_id(1)
    info = task.recurring_info
    print(f"Recurrence Pattern: {info.recurrence_pattern}")
    print(f"Start Date: {info.start_date}")
    print(f"End Date: {info.end_date}")
    print(f"Duration: {info.duration}")
    print(f"Occurrences: {info.occurrences}")
    print(f"Weekly Days: {info.weekly_days}")
    print(f"WeeklyRepetitions: {info.weekly_repetitions}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
