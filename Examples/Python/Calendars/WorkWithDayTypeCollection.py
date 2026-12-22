"""Manipulate the weekdays of calendar exceptions.

Source: Examples/CSharp/ExDayTypeCollection.cs, WorkWithDayTypeCollection.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CalendarException, CalendarExceptionType, DayType, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "WeeklyDayTypeException.mpp")
    calendar = project.calendars.get_by_uid(1)
    for exception in calendar.exceptions:
        print(f"Exception Name: {exception.name}")
        print(f"Days of week count: {len(exception.days_of_week)}")
        for day_type in exception.days_of_week:
            print(f"Day type: {day_type}")
        print()

    exc1 = calendar.exceptions[0]
    if DayType.MONDAY not in exc1.days_of_week:
        exc1.days_of_week.insert(0, DayType.WEDNESDAY)
    exc2 = calendar.exceptions[1]
    if DayType.SUNDAY in exc2.days_of_week:
        exc2.days_of_week.remove(DayType.SUNDAY)
    print(f"Remove {exc2.days_of_week[0]} day type from exception by index...")
    del exc2.days_of_week[0]

    exc4 = CalendarException()
    exc4.name = "Weekly Exception 2"
    exc4.from_date = datetime(2020, 4, 13)
    exc4.to_date = datetime(2020, 4, 18)
    exc4.occurrences = 3
    exc4.type = CalendarExceptionType.WEEKLY
    exc4.days_of_week.extend([DayType.MONDAY, DayType.THURSDAY])
    calendar.exceptions.append(exc4)
    exc3 = calendar.exceptions[2]
    exc3.days_of_week.clear()
    exc3.days_of_week.extend(list(exc4.days_of_week))

    print(f"Days of week for exception: {exc3.name}")
    for day_type in exc3.days_of_week:
        print(f"Day type: {day_type}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
