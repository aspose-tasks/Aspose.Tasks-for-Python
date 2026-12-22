"""Enumerate dates affected by a calendar exception.

Source: Examples/CSharp/ExCalendarException.cs, GetExceptionDates.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:GetExceptionDates
    project = Project(data_dir / "CalendarExceptions.mpp")
    calendar = project.calendars.get_by_uid(1)
    calendar_exception = calendar.exceptions[0]
    for date in calendar_exception.get_exception_dates():
        print(date)
    # ExEnd:GetExceptionDates


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
