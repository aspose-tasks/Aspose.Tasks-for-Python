"""Customize task-specific and category-specific Gantt styles.

Source: Examples/CSharp/ExGanttBarStyle.cs, CustomizeGanttChartViewBarStyles.
"""
from pathlib import Path
from aspose.tasks import Project, Field, Tsk, ViewScreen
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import Timescale, GanttBarShowFor, GanttBarMiddleShape, GanttBarEndShape
from aspose.tasks.types import Color


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    project = Project(data_dir / "Project2.mpp")
    view = next(view for view in project.views if view.screen == ViewScreen.GANTT)
    options = PdfSaveOptions()
    options.timescale = Timescale.DEFINED_IN_VIEW
    options.view_settings = view
    for style in view.custom_bar_styles:
        if style.show_for_task_uid != 4:
            continue
        style.left_field = Field.TASK_NAME
        style.inside_bar_text_converter = lambda task: f"Hours rem.: {int(task[Tsk.REMAINING_WORK].time_span.total_seconds() / 3600)}"
        style.middle_shape_color = Color.green
        style.middle_shape = GanttBarMiddleShape.LINE_TOP
        style.start_shape = GanttBarEndShape.LEFT_BRACKET
        style.start_shape_color = Color.aqua
        style.end_shape = GanttBarEndShape.RIGHT_BRACKET
        style.end_shape_color = Color.aquamarine
    for style in view.bar_styles:
        if GanttBarShowFor.MILESTONE not in style.show_for_categories:
            continue
        style.start_shape = GanttBarEndShape.DIAMOND
        style.right_field = Field.TASK_ACTUAL_FINISH
        style.top_bar_text_converter = lambda task: str(task[Tsk.ACTUAL_START].day)
    project.save(output_dir / "WorkWithGanttChartViewBarStyles_out.pdf", options)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
