"""Create a 24-hour calendar.

Source: Examples/CSharp/ExCalendar.cs, Make24HourCalendar2.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project, Calendar


def run(output_dir: Path):
    # ExStart
    project = Project()
    calendar = project.calendars.add("24 Hours")
    calendar = Calendar.make_24_hour_calendar(calendar)
    print(f"Hours: {calendar.get_working_hours(datetime(2020, 4, 8, 8)).total_seconds() / 3600}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
