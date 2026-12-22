"""Iterate over calendars.

Source: Examples/CSharp/ExCalendarCollection.cs, IterateOverCalendars.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project5.mpp")
    print(f"Number of calendars in the project: {len(project.calendars)}")
    calendars = list(project.calendars)
    for calendar in calendars:
        print(f"Calendar Name: {calendar.name}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
