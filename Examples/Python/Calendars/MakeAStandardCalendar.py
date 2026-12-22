"""Create a standard calendar.

Source: Examples/CSharp/ExCalendarCollection.cs, MakeAStandardCalendar.
"""
from pathlib import Path
from aspose.tasks import Calendar, Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:MakeAStandardCalendar
    project = Project()
    calendar = project.calendars.add("New Standard Calendar")
    Calendar.make_standard_calendar(calendar)
    project.save(output_dir / "MakeAStandardCalendar_out.xml", SaveFileFormat.XML)
    # ExEnd:MakeAStandardCalendar


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
