"""Read calendar identifiers and names.

Source: Examples/CSharp/ExCalendar.cs, RetrieveCalendarInfo.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:RetrieveCalendarInfo
    project = Project(data_dir / "RetrieveCalendarInfo.mpp")
    for calendar in project.calendars:
        if calendar.name is None:
            continue
        print(f"Calendar UID: {calendar.uid}")
        print(f"Calendar Name: {calendar.name}")
    # ExEnd:RetrieveCalendarInfo


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
