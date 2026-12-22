"""Customize, inspect, remove and copy calendar weekdays.

Source: Examples/CSharp/ExWeekDayCollection.cs, CreateCustomizedWeekDayCollection.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Calendar, DayType, Project, WeekDay, WorkingTime


def run(output_dir: Path):
    # ExStart
    project = Project()
    calendar = project.calendars.get_by_name("Standard")
    days = calendar.week_days
    days.clear()
    for day_type in (DayType.MONDAY, DayType.TUESDAY, DayType.WEDNESDAY, DayType.THURSDAY, DayType.FRIDAY):
        days.append(WeekDay.create_default_working_day(day_type))
    saturday = WeekDay.create_default_working_day(DayType.SATURDAY)
    sunday = WeekDay.create_default_working_day(DayType.SUNDAY)
    days.append(saturday)
    days.append(sunday)
    friday = WeekDay(DayType.FRIDAY, [WorkingTime(datetime(2020, 4, 13, 8), datetime(2020, 4, 13, 12))])
    if friday in days:
        days.insert(4, friday)

    print(f"Calendar: {calendar.name}")
    print(f"Week days count: {len(days)}")
    for day in days:
        print(day.day_type)
        for time in day.working_times:
            print(f"From: {time.from_address}")
            print(f"To: {time.to}\n")

    del days[5]
    if saturday in days and days.index(saturday) > 0:
        days.remove(sunday)

    print("Working times after weekend was removed:")
    for day in list(days):
        print(day.day_type)
        for time in day.working_times:
            print(f"From: {time.from_address}")
            print(f"To: {time.to}\n")

    hour24_calendar = project.calendars.add("24 Hours")
    Calendar.make_24_hour_calendar(hour24_calendar)
    for day in list(days):
        hour24_calendar.week_days.append(day)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
