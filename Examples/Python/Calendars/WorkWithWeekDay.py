"""Define working weekdays and an exception day.

Source: Examples/CSharp/ExWeekDay.cs, WorkWithWeekDay.
"""
from pathlib import Path
import calendar as calendar_module
from datetime import datetime

from aspose.tasks import DayType, Project, WeekDay, WorkingTime


def run(output_dir: Path):
    # ExStart
    project = Project()
    calendar = project.calendars.add("Calendar1")
    calendar.week_days.append(WeekDay.create_default_working_day(DayType.MONDAY))
    calendar.week_days.append(WeekDay(DayType.TUESDAY, WorkingTime(9, 11), WorkingTime(12, 18)))
    calendar.week_days.append(WeekDay.create_default_working_day(DayType.WEDNESDAY))
    calendar.week_days.append(WeekDay.create_default_working_day(DayType.THURSDAY))

    exception_day = WeekDay.create_default_working_day(DayType.EXCEPTION)
    exception_day.from_date = datetime(2020, 4, 27)
    exception_day.to_date = datetime(2020, 4, 30)
    exception_day.day_working = False
    calendar.week_days.append(exception_day)
    print(f"The from date is: {exception_day.from_date}")
    print(f"The to date is: {exception_day.to_date}\n")

    calendar.week_days.append(WeekDay(DayType.SATURDAY))
    calendar.week_days.append(WeekDay(DayType.SUNDAY))

    working_times = [WorkingTime(9, 12), WorkingTime(13, 16)]
    day_type = WeekDay.cast_to_day_type(calendar_module.FRIDAY)
    week_day = WeekDay(day_type, working_times)
    week_day.day_working = True
    print(f"The day type is: {week_day.day_type}")
    print(f"The from date is: {week_day.from_date}")
    print(f"The to date is: {week_day.to_date}")
    calendar.week_days.append(week_day)

    for day in calendar.week_days:
        print(f"Day Type: {day.day_type}")
        print(f"Is working day: {day.day_working}")
        print(f"Working Time (Hours): {day.get_working_time().total_seconds() / 3600}\n")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
