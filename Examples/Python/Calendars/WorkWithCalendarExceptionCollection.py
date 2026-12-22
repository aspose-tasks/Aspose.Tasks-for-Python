"""Create, enumerate and remove calendar exceptions.

Source: Examples/CSharp/ExCalendarExceptionCollection.cs, WorkWithCalendarExceptionCollection.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Calendar, CalendarException, Project, WorkingTime


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:UseCalendarExceptionCollection
    project = Project(data_dir / "project_update_test.mpp")
    calendar = project.calendars.get_by_uid(3)
    calendar.exceptions.clear()
    Calendar.make_standard_calendar(calendar)

    exception = CalendarException()
    exception.from_date = datetime(2020, 3, 30, 8)
    exception.to_date = datetime(2020, 4, 3, 17)
    exception.day_working = True
    exception.name = "Exception 1"
    exception.working_times.add(WorkingTime(9, 13))
    exception.working_times.add(WorkingTime(14, 19))
    calendar.exceptions.append(exception)

    non_working_exceptions = []
    for name, start, finish in (
        ("Exception 2", datetime(2020, 4, 13, 8), datetime(2020, 4, 18, 17)),
        ("Exception 3", datetime(2020, 4, 6, 8), datetime(2020, 4, 10, 17)),
    ):
        item = CalendarException()
        item.from_date = start
        item.to_date = finish
        item.day_working = False
        item.name = name
        non_working_exceptions.append(item)
    calendar.exceptions.add_range(non_working_exceptions)

    print(f"Exceptions of calendar {calendar.exceptions.parent_calendar.name}:")
    print(f"Exceptions count: {len(calendar.exceptions)}\n")
    for item in calendar.exceptions:
        print(f"Name: {item.name}")
        print(f"From Date: {item.from_date}")
        print(f"To Date: {item.to_date}")
        print(f"Is day working: {item.day_working}\n")

    print("Remove calendar exceptions...")
    for item in list(calendar.exceptions):
        print(f"Remove exception: {item.name}\n")
        calendar.exceptions.remove(item)
    # ExEnd:UseCalendarExceptionCollection


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
