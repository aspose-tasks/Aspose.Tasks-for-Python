"""Create a deep copy of a weekday.

Source: Examples/CSharp/ExWeekDay.cs, WeekDayClone.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project2.mpp")
    calendar = project.calendars.get_by_uid(1)
    week_day1 = calendar.week_days[0]
    week_day2 = week_day1.clone()
    for label, day in ((1, week_day1), (2, week_day2)):
        print(f"WeekDay {label} Day Type: {day.day_type}")
        print(f"WeekDay {label} Day Working: {day.day_working}")
        print(f"WeekDay {label} From Date: {day.from_date}")
        print(f"WeekDay {label} To Date: {day.to_date}")
        print(f"WeekDay {label} WorkingTimes: {day.working_times}")
    print(f"Are weekdays equal: {week_day1 == week_day2}")
    print(f"Are weekdays equal (by reference): {week_day1 is week_day2}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
