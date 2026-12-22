"""Define and inspect working times in a calendar.

Source: Examples/CSharp/ExWorkingTime.cs, WorkWithWorkingTime.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import DayType, Prj, Project, WeekDay, WorkingTime


def run(output_dir: Path):
    # ExStart
    project = Project()
    calendar = project.calendars.add("MyCalendar", project.calendars.get_by_name("Standard"))
    working_times = [
        WorkingTime(datetime(1, 1, 1, 9), datetime(1, 1, 1, 12)),
        WorkingTime(datetime(1, 1, 1, 13), datetime(1, 1, 1, 18)),
    ]
    for day in (DayType.MONDAY, DayType.TUESDAY, DayType.WEDNESDAY, DayType.THURSDAY, DayType.FRIDAY):
        calendar.week_days.append(WeekDay(day, working_times))
    for day in (DayType.SATURDAY, DayType.SUNDAY):
        calendar.week_days.append(WeekDay(day))
    project[Prj.CALENDAR] = calendar

    print(f"Work Week Number: {len(calendar.week_days)}")
    for day in calendar.week_days:
        print(day.day_type)
        for working_time in day.working_times:
            print(working_time.from_address)
            print(working_time.to)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
