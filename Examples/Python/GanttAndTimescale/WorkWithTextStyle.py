"""Customize text styles for overallocated resources.

Source: Examples/CSharp/ExTextStyle.cs, WorkWithTextStyle.
"""
from pathlib import Path
from aspose.tasks import Project, BackgroundPattern
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PresentationFormat, TextStyle, TextItemType, FontDescriptor, FontStyles
from aspose.tasks.types import Color


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithTextStyle
    project = Project(data_dir / "CreateProject2.mpp")
    options = PdfSaveOptions()
    options.presentation_format = PresentationFormat.RESOURCE_SHEET
    style = TextStyle()
    style.color = Color.orange_red
    style.font = FontDescriptor("monospace", 10, FontStyles.BOLD | FontStyles.ITALIC)
    style.item_type = TextItemType.OVERALLOCATED_RESOURCES
    style.background_color = Color.aqua
    style.background_pattern = BackgroundPattern.DARK_DITHER
    options.text_styles = [style]
    project.save(output_dir / "CustomizeTextStyle_out.pdf", options)
    # ExEnd:WorkWithTextStyle


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
