"""Read work intervals for a day.

Source: Examples/CSharp/ExCalendar.cs, GetWorkingTimes.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project1.mpp")
    calendar = project.calendars.get_by_uid(1)
    times = calendar.get_working_times(datetime(2020, 4, 8, 8))
    for time in times:
        print(f"From: {time.from_address}")
        print(f"To: {time.to}")
    # ExEnd
    assert len(times) == 2


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
