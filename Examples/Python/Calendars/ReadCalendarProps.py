"""Read project calendar properties.

Source: Examples/CSharp/ExCalendar.cs, ReadCalendarProps.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadCalendarProps
    project = Project(data_dir / "Project_GeneralCalendarProperties.xml")
    for calendar in project.calendars:
        if calendar.name is None:
            continue
        print(f"UID: {calendar.uid} Name: {calendar.name}")
        print("Base Calendar:", "Self" if calendar.is_base_calendar else calendar.base_calendar.name)
        for day in calendar.week_days:
            print(f"Day Type: {day.day_type} Hours: {day.get_working_time()}")
    # ExEnd:ReadCalendarProps


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
