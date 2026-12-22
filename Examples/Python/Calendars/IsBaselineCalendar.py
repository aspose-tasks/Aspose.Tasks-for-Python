"""Check whether a calendar is a baseline calendar.

Source: Examples/CSharp/ExCalendar.cs, IsBaselineCalendar.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "IsBaselineCalendar.mpp")
    calendar = project.calendars.get_by_uid(3)
    print(f"Is baseline calendar: {calendar.is_baseline_calendar}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
