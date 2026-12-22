"""Create a task-specific custom bar style.

Source: Examples/CSharp/ExGanttChartView.cs, ImplementCustomBarStyle.
"""
from pathlib import Path
from aspose.tasks import Field, Project
from aspose.tasks.types import Color
from aspose.tasks.visualization import GanttBarStyle, GanttBarMiddleShape, GanttBarFillPattern, GanttBarEndShape
from aspose.tasks.saving import MPPSaveOptions
from aspose.tasks import OperationNotSupportedError


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        data_dir = Path(__file__).resolve().parents[2] / "Data"
        project = Project(data_dir / "Blank2010.mpp")
        project.root_task.children.add("Task")
        style = GanttBarStyle()
        style.show_for_task_uid = 1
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
        project.default_view.custom_bar_styles.append(style)
        options = MPPSaveOptions()
        options.write_view_data = True
        project.save(output_dir / "ImplementCustomBarStyleWriting_out.mpp", options)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
