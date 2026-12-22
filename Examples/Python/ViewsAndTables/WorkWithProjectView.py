"""Render default views and custom columns.

Source: Examples/CSharp/ExProjectView.cs, WorkWithProjectView.
"""
from pathlib import Path
from aspose.tasks import Project, Field
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import Timescale, ProjectView, GanttChartColumn, PresentationFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    for name, factory in (
        ("AssignmentView", ProjectView.get_default_assignment_view),
        ("GanttChartView", ProjectView.get_default_gantt_chart_view),
        ("ResourceSheetView", ProjectView.get_default_resource_sheet_view),
        ("ResourceUsageView", ProjectView.get_default_resource_usage_view),
        ("TaskSheetView", ProjectView.get_default_task_sheet_view),
    ):
        project = Project(data_dir / "Project2.mpp")
        options = PdfSaveOptions()
        options.timescale = Timescale.MONTHS
        options.view = factory()
        project.save(output_dir / f"WorkWithProjectView_{name}_out.pdf", options)
    # ExEnd
    # ExStart
    project = Project(data_dir / "Project2.mpp")
    options = PdfSaveOptions()
    columns = [GanttChartColumn(name, width, field) for name, width, field in (
        ("Name", 100, Field.TASK_NAME), ("Start", 100, Field.TASK_START), ("Finish", 100, Field.TASK_FINISH),
        ("Cost2", 80, Field.TASK_COST2), ("Number6", 80, Field.TASK_NUMBER6), ("Date6", 80, Field.TASK_DATE6),
        ("Flag6", 80, Field.TASK_FLAG6), ("Flag18", 80, Field.TASK_FLAG18), ("Duration6", 80, Field.TASK_DURATION6),
    )]
    options.view = ProjectView(columns)
    for column in options.view.columns:
        print(f"Column Name: {column.name}")
    options.presentation_format = PresentationFormat.TASK_USAGE
    project.save(output_dir / "TaskUsageProjectView_Columns.pdf", options)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
