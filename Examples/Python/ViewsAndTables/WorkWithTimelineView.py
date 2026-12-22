"""Configure a timeline view and add tasks.

Source: Examples/CSharp/ExTimelineView.cs, WorkWithTimelineView.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError
from datetime import datetime
from aspose.tasks import DateFormat, TimelineView, TimeUnitType, Tsk
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        project = Project()
        view = TimelineView()
        view.date_format = DateFormat.DATE_DDD_DD
        view.display_overlapped = True
        view.show_pan_zoom = True
        view.show_timescale = True
        view.show_today = True
        view.text_lines_count = 2
        print(f"Show Dates: {view.show_dates}")
        project.views.append(view)
        task1 = project.root_task.children.add("Task 1")
        task1[Tsk.START] = datetime(2020, 4, 29, 8)
        task1[Tsk.DURATION] = project.get_duration(24, TimeUnitType.HOUR)
        task2 = project.root_task.children.add("Task 2")
        task2[Tsk.START] = datetime(2020, 4, 29, 8)
        task2[Tsk.DURATION] = project.get_duration(40, TimeUnitType.HOUR)
        project.save(output_dir / "SetTimeScaleCount_out.pdf", SaveFileFormat.PDF)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
