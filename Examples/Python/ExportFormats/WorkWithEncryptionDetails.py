"""Set user and owner passwords for PDF encryption.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, WorkWithEncryptionDetails.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions, PdfEncryptionDetails, PdfEncryptionAlgorithm
from aspose.tasks.visualization import PresentationFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithEncryptionDetails
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    encryption_details = PdfEncryptionDetails("userPassword", "ownerPassword", PdfEncryptionAlgorithm.RC4_128)
    options = PdfSaveOptions()
    options.encryption_details = encryption_details
    options.presentation_format = PresentationFormat.GANTT_CHART
    project.save(output_dir / "WorkWithEncryptionDetails_out.pdf", options)
    # ExEnd:WorkWithEncryptionDetails


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
