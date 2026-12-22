"""Create a work week and inspect its working times.

Source: Examples/CSharp/ExWorkWeek.cs, WorkWithWorkWeek.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Calendar, DayType, Project, WeekDay, WorkWeek


def run(output_dir: Path):
    # ExStart
    project = Project()
    calendar = project.calendars.add("Standard")
    Calendar.make_standard_calendar(calendar)

    item = WorkWeek()
    item.name = "My Work Week"
    item.from_date = datetime(2020, 4, 13, 8)
    item.to_date = datetime(2020, 4, 17, 17)
    for day_type in (DayType.MONDAY, DayType.TUESDAY, DayType.WEDNESDAY, DayType.THURSDAY, DayType.FRIDAY):
        item.week_days.append(WeekDay.create_default_working_day(day_type))
    for day_type in (DayType.SATURDAY, DayType.SUNDAY):
        item.week_days.append(WeekDay(day_type))
    calendar.work_weeks.append(item)

    print(f"Work Week Number: {len(calendar.week_days)}")
    for work_week in calendar.work_weeks:
        print(f"Name: {work_week.name}")
        print(f"Parent calendar name: {calendar.name}")
        print(f"From Date: {work_week.from_date}")
        print(f"To Date: {work_week.to_date}\n")
        for day in work_week.week_days:
            print(day.day_type)
            for time in day.working_times:
                print(time.from_address)
                print(time.to)
        print()
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
