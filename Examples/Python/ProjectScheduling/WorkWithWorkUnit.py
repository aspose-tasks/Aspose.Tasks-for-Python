"""Calculate working hours over a date range.

Source: Examples/CSharp/ExWorkUnit.cs, WorkWithWorkUnit.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project1.mpp")
    calendar = project.calendars.get_by_uid(1)
    work_unit = calendar.get_working_hours(datetime(2020, 4, 8, 8), datetime(2020, 4, 9, 17))
    print(f"From: {work_unit.from_}")
    print(f"To: {work_unit.to}")
    print(f"Working hours: {work_unit.working_hours}")
    # ExEnd
    assert work_unit.working_hours.total_seconds() / 3600 == 16


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
