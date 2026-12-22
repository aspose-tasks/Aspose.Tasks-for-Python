"""Customize working time collections for weekends.

Source: Examples/CSharp/ExWorkingTimeCollection.cs, CreateCustomizedWorkingTimeCollection.
"""
from pathlib import Path
from aspose.tasks import DayType, Project, WeekDay, WorkingTime


def run(output_dir: Path):
    # ExStart
    project = Project()
    calendar = project.calendars.add("Custom Calendar")
    for day in (DayType.MONDAY, DayType.TUESDAY, DayType.WEDNESDAY, DayType.THURSDAY, DayType.FRIDAY):
        calendar.week_days.append(WeekDay.create_default_working_day(day))

    saturday = WeekDay(DayType.SATURDAY)
    for time in (WorkingTime(8, 12), WorkingTime(13, 15)):
        saturday.working_times.add(time)

    print(f"Saturday working period number: {len(saturday.working_times)}")
    for time in saturday.working_times:
        print(f"From Time: {time.from_address}")
        print(f"To Time: {time.to}")
    print()

    sunday = WeekDay(DayType.SUNDAY, [WorkingTime(10, 15)])
    working_times = list(sunday.working_times)
    print(f"Sunday working period number: {len(working_times)}")
    for time in working_times:
        print(f"From Time: {time.from_address}")
        print(f"To Time: {time.to}")
    print()

    calendar.week_days.append(saturday)
    calendar.week_days.append(sunday)
    for day in calendar.week_days:
        print(f"{day.day_type}:")
        for time in day.working_times:
            print(time.from_address)
            print(time.to)
        print()
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
