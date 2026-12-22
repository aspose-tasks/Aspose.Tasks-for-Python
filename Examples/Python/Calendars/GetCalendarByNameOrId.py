"""Find calendars by name and UID.

Source: Examples/CSharp/ExCalendarCollection.cs, GetCalendarByNameOrId.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project5.mpp")
    calendar_by_name = project.calendars.get_by_name("TestCalendar")
    calendar_by_uid = project.calendars.get_by_uid(4)

    print(f"Calendar Name: {calendar_by_name.name}")
    print(f"Calendar Name: {calendar_by_uid.name}")
    print(f"Are calendars equal: {calendar_by_name == calendar_by_uid}")
    # ExEnd
    assert calendar_by_name == calendar_by_uid


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
