"""Customize the text style of overallocated resources.

Source: Examples/CSharp/ExTextItemType.cs, CustomizeTextStyle.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.types import Color
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import FontStyles, PresentationFormat, TextItemType, TextStyle


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "CreateProject2.mpp")
    options = PdfSaveOptions()
    options.presentation_format = PresentationFormat.RESOURCE_SHEET
    style = TextStyle(FontStyles.ITALIC | FontStyles.BOLD)
    style.color = Color.orange_red
    style.item_type = TextItemType.OVERALLOCATED_RESOURCES
    options.text_styles = [style]
    project.save(output_dir / "CustomizeTextStyle_out.pdf", options)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
