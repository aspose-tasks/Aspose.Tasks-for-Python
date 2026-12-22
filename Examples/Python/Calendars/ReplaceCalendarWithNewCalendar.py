"""Replace an existing calendar.

Source: Examples/CSharp/ExCalendarCollection.cs, ReplaceCalendarWithNewCalendar.
"""
from pathlib import Path
from aspose.tasks import OperationNotSupportedError, Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:ReplaceCalendarWithNewCalendar
        project = Project(data_dir / "Project5.mpp")
        calendar = project.calendars.get_by_name("TestCalendar")
        if calendar is not None:
            project.calendars.remove(calendar)
        project.calendars.add("New Calendar")
        project.save(output_dir / "ReplaceCalendarWithNewCalendar_out.mpp", SaveFileFormat.MPP)
        # ExEnd:ReplaceCalendarWithNewCalendar
    except OperationNotSupportedError as error:
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
