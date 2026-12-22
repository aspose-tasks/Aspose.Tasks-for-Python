"""Read the date ranges of calendar exceptions.

Source: Examples/CSharp/ExCalendar.cs, RetrieveCalendarExceptions.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:RetrieveCalendarExceptions
    project = Project(data_dir / "project_RetrieveExceptions_test.mpp")
    for calendar in project.calendars:
        for exception in calendar.exceptions:
            print(f"From: {exception.from_date.date()}")
            print(f"To: {exception.to_date.date()}")
    # ExEnd:RetrieveCalendarExceptions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
