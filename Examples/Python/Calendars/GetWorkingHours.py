"""Read working hours for one day.

Source: Examples/CSharp/ExCalendar.cs, GetWorkingHours.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project1.mpp")
    calendar = project.calendars.get_by_uid(1)
    hours = calendar.get_working_hours(datetime(2020, 4, 10)).total_seconds() / 3600
    print(hours)
    # ExEnd
    assert hours == 8


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
