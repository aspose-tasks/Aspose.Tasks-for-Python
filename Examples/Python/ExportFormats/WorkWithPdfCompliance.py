"""Render a PDF/A-1b Gantt chart.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, WorkWithPdfCompliance.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions, PdfCompliance
from aspose.tasks.visualization import PresentationFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithPdfCompliance
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = PdfSaveOptions()
    options.compliance = PdfCompliance.PDF_A1B
    options.presentation_format = PresentationFormat.GANTT_CHART
    project.save(output_dir / "WorkWithPdfCompliance_out.pdf", options)
    # ExEnd:WorkWithPdfCompliance


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
