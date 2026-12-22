"""Specify a custom PDF paper size in points.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, WorkWithCustomPageSize.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PresentationFormat
from aspose.tasks.types import SizeF


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithCustomPageSize
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = PdfSaveOptions()
    options.presentation_format = PresentationFormat.GANTT_CHART
    options.custom_page_size = SizeF(5.8 * 72, 8.3 * 72)
    project.save(output_dir / "WorkWithCustomPageSize_out.pdf", options)
    # ExEnd:WorkWithCustomPageSize


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
