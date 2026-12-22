"""Create a night-shift calendar.

Source: Examples/CSharp/ExCalendar.cs, MakeNightShiftCalendar2.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project, Calendar


def run(output_dir: Path):
    # ExStart
    project = Project()
    calendar = project.calendars.add("Night Shift")
    calendar = Calendar.make_night_shift_calendar(calendar)
    for time in calendar.get_working_times(datetime(2020, 4, 8)):
        print(f"From: {time.from_address}")
        print(f"To: {time.to}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
