"""Delete a project calendar.

Source: Examples/CSharp/ExCalendar.cs, DeleteCalendar.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:DeleteCalendar
    project = Project(data_dir / "BrokenCalendar.mpp")
    calendar = project.calendars.get_by_name("Broken Calendar")
    calendar.delete()
    # ExEnd:DeleteCalendar
    assert len(project.calendars) == 1


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
