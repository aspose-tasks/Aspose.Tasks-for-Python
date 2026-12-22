"""Set default working time for weekdays.

Source: Examples/CSharp/ExWeekDay.cs, WorkWithSetDefaultWorkingTime.
"""
from pathlib import Path
from aspose.tasks import DayType, Project, WeekDay


def run(output_dir: Path):
    # ExStart
    project = Project()
    calendar = project.calendars.add("Calendar1")
    calendar.week_days.clear()

    for day_type in (DayType.MONDAY, DayType.TUESDAY, DayType.WEDNESDAY, DayType.THURSDAY, DayType.FRIDAY):
        day = WeekDay(day_type)
        WeekDay.set_default_working_time(day)
        calendar.week_days.append(day)
    for day_type in (DayType.SATURDAY, DayType.SUNDAY):
        day = WeekDay(day_type)
        day.day_working = False
        calendar.week_days.append(day)

    for day in calendar.week_days:
        print(f"Day Type: {day.day_type}")
        print(f"Is working day: {day.day_working}")
        print(f"Working Time (Hours): {day.get_working_time().total_seconds() / 3600}")
        print()
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
