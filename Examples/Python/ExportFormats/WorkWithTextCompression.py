"""Set Flate compression for PDF content.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, WorkWithTextCompression.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions, PdfTextCompression, PdfCompliance
from aspose.tasks.visualization import PresentationFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithTextCompression
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = PdfSaveOptions()
    options.text_compression = PdfTextCompression.FLATE
    options.presentation_format = PresentationFormat.GANTT_CHART
    options.compliance = PdfCompliance.PDF_A1B
    project.save(output_dir / "WorkWithTextCompression_out.pdf", options)
    # ExEnd:WorkWithTextCompression


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
