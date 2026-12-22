"""Render the resource sheet.

Source: Examples/CSharp/ExPresentationFormat.cs, RenderResourceSheetView.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PresentationFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:RenderResourceSheetView
    project = Project(data_dir / "ResourceSheetView.mpp")
    options = PdfSaveOptions()
    options.presentation_format = PresentationFormat.RESOURCE_SHEET
    project.save(output_dir / "ResourceSheetView_out.pdf", options)
    # ExEnd:RenderResourceSheetView


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
