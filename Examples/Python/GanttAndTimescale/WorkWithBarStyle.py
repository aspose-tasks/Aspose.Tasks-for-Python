"""Customize milestone bar style and text.

Source: Examples/CSharp/ExBarStyle.cs, WorkWithBarStyle.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import BarStyle, BarItemType, BarShape, Shape, TextStyle
from aspose.tasks.types import Color


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    project = Project(data_dir / "Project2.mpp")
    options = PdfSaveOptions()
    style = BarStyle()
    style.item_type = BarItemType.MILESTONE
    style.bar_color = Color.green
    style.bar_shape = BarShape.HALF_HEIGHT
    style.start_shape = Shape.LEFT_BRACKET
    style.start_shape_color = Color.aqua
    style.end_shape = Shape.RIGHT_BRACKET
    style.end_shape_color = Color.aquamarine
    style.text_style = TextStyle()
    style.text_style.background_color = Color.black

    def left_text(task):
        name = task[Tsk.NAME]
        if not name.startswith("T"):
            task[Tsk.NAME] = "T" + name
        return task[Tsk.NAME]

    style.left_bar_text_converter = left_text
    options.bar_styles = [style]
    # PdfSaveOptions produces PDF, irrespective of the filename.
    project.save(output_dir / "WorkWithBarStyle_out.pdf", options)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
