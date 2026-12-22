"""Define and remove calendar exceptions.

Source: Examples/CSharp/ExCalendarException.cs, DefineCalendarExceptions.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CalendarException, CalendarExceptionType, Month, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:DefineCalendarExceptions
    project = Project(data_dir / "project_test.mpp")
    calendar = project.calendars.add("Calendar1")

    exception = CalendarException()
    exception.name = "New Calendar Exception"
    exception.entered_by_occurrences = False
    exception.from_date = datetime(2009, 12, 24)
    exception.to_date = datetime(2009, 12, 31, 23, 59)
    exception.type = CalendarExceptionType.DAILY
    exception.month = Month.DECEMBER
    exception.day_working = False
    print("Is date an exception date:", exception.check_exception(datetime(2009, 12, 26, 8)))
    calendar.exceptions.append(exception)

    cal = project.calendars[0]
    if len(cal.exceptions) > 1:
        cal.exceptions.remove(cal.exceptions[0])
    exception2 = CalendarException()
    exception2.from_date = datetime(2009, 1, 1)
    exception2.to_date = datetime(2009, 1, 3)
    cal.exceptions.append(exception2)

    for exc in cal.exceptions:
        print(f"Name: {exc.name}")
        print(f"From: {exc.from_date.date()}")
        print(f"To: {exc.to_date.date()}")
    # ExEnd:DefineCalendarExceptions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
