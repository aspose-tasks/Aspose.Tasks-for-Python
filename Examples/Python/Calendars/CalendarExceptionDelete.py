"""Delete a calendar exception.

Source: Examples/CSharp/ExCalendarException.cs, CalendarExceptionDelete.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "CalendarExceptions.mpp")
    calendar = project.calendars[0]
    print(f"Calendar Name: {calendar.name}")
    print(f"Calendar Exception Count: {len(calendar.exceptions)}")
    calendar.exceptions[0].delete()
    print(f"Calendar Exception Count: {len(calendar.exceptions)}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
