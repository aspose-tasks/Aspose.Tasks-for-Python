"""Create a category-specific Gantt bar style.

Source: Examples/CSharp/ExGanttBarStyle.cs, TestCanAddCommonBarStyle2010.
"""
from pathlib import Path
from aspose.tasks import Project, Field
from aspose.tasks.visualization import GanttBarStyle, GanttBarMiddleShape, GanttBarFillPattern, GanttBarEndShape, GanttBarShowFor
from aspose.tasks.types import Color


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project2.mpp")
    style = GanttBarStyle()
    style.middle_shape = GanttBarMiddleShape.RECTANGLE_BOTTOM
    style.middle_fill_pattern = GanttBarFillPattern.MEDIUM_FILL
    style.middle_shape_color = Color.blue
    style.start_shape = GanttBarEndShape.ARROW_DOWN
    style.start_shape_color = Color.red
    style.end_shape = GanttBarEndShape.ARROW_UP
    style.end_shape_color = Color.yellow
    style.left_field = Field.TASK_RESOURCE_NAMES
    style.right_field = Field.TASK_NAME
    style.top_field = Field.TASK_START
    style.bottom_field = Field.TASK_FINISH
    style.inside_field = Field.TASK_DURATION
    style.show_for_task_uid = None
    style.show_for_categories = [GanttBarShowFor.ACTIVE, GanttBarShowFor.NOT_SUMMARY, GanttBarShowFor.MILESTONE, GanttBarShowFor.FINISHED]
    style.name = "My common style"
    project.default_view.bar_styles.append(style)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
