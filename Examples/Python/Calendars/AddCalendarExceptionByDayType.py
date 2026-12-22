"""Define a weekly calendar exception.

Source: Examples/CSharp/ExCalendarException.cs, AddCalendarExceptionByDayType.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CalendarException, CalendarExceptionType, DayType, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "project_test.mpp")
    calendar = project.calendars.add("Calendar1")
    exception = CalendarException()
    exception.type = CalendarExceptionType.WEEKLY
    exception.from_date = datetime(2020, 4, 6)
    exception.to_date = datetime(2020, 4, 12)
    exception.days_of_week.append(DayType.FRIDAY)
    print("Is date an exception date:", exception.check_exception(datetime(2020, 4, 10)))
    calendar.exceptions.append(exception)
    # ExEnd
    assert exception.check_exception(datetime(2020, 4, 10))


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
