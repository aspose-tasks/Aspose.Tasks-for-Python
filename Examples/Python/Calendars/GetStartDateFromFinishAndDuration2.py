"""Calculate a start date from finish and duration.

Source: Examples/CSharp/ExCalendar.cs, GetStartDateFromFinishAndDuration2.
"""
from pathlib import Path
from datetime import datetime, timedelta

from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project1.mpp")
    calendar = project.calendars.get_by_uid(1)
    duration = timedelta(hours=16)
    print(calendar.get_start_date_from_finish_and_duration(datetime(2020, 4, 10, 9), duration))
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
