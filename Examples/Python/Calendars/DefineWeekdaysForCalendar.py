"""Create a calendar with a short Friday.

Source: Examples/CSharp/ExCalendar.cs, DefineWeekdaysForCalendar.
"""
from pathlib import Path
from aspose.tasks import Project, DayType, WeekDay, WorkingTime


def run(output_dir: Path):
    # ExStart:DefineWeekdaysForCalendar
    project = Project()
    calendar = project.calendars.add("Calendar1")
    for day in (DayType.MONDAY, DayType.TUESDAY, DayType.WEDNESDAY, DayType.THURSDAY):
        calendar.week_days.append(WeekDay.create_default_working_day(day))
    for day in (DayType.SATURDAY, DayType.SUNDAY):
        calendar.week_days.append(WeekDay(day))
    friday = WeekDay(DayType.FRIDAY)
    friday.working_times.add(WorkingTime(9, 12))
    friday.working_times.add(WorkingTime(13, 16))
    friday.day_working = True
    calendar.week_days.append(friday)
    # ExEnd:DefineWeekdaysForCalendar


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
