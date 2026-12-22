"""Set the project calendar and inspect its weekdays.

Source: Examples/CSharp/ExPrj.cs, GetSetCalendar.
"""
from pathlib import Path
from aspose.tasks import Calendar, Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    calendar = project.calendars.add("Standard")
    Calendar.make_standard_calendar(calendar)
    project[Prj.CALENDAR] = calendar
    print(f"Calendar: {project[Prj.CALENDAR].name}")
    for week_day in calendar.week_days:
        print(week_day.from_date)
        print(week_day.to_date)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
