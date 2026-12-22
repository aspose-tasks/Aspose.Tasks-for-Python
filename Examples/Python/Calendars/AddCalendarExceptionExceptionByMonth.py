"""Define a monthly calendar exception.

Source: Examples/CSharp/ExCalendarException.cs, AddCalendarExceptionExceptionByMonth.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CalendarException, CalendarExceptionType, Month, MonthItemType, MonthPosition, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "project_test.mpp")
    calendar = project.calendars.add("Calendar1")
    exception = CalendarException()
    exception.type = CalendarExceptionType.MONTHLY_BY_DAY
    exception.from_date = datetime(2010, 1, 1)
    exception.to_date = datetime(2020, 12, 31)
    exception.month = Month.DECEMBER
    exception.month_day = 1
    exception.month_item = MonthItemType.UNDEFINED
    exception.month_position = MonthPosition.LAST
    exception.period = 5
    print("Is date an exception date:", exception.check_exception(datetime(2012, 12, 1)))
    calendar.exceptions.append(exception)
    # ExEnd
    assert exception.check_exception(datetime(2012, 12, 1))


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
