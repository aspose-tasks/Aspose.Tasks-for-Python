"""Create calendars and a derived calendar.

Source: Examples/CSharp/ExCalendarCollection.cs, CreateCalendar.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    # ExStart
    project = Project()
    project.calendars.add("Calendar")
    parent = project.calendars.add("Parent")
    project.calendars.add("Child", parent)
    for calendar in project.calendars:
        print(f"Calendar Name: {calendar.name}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
