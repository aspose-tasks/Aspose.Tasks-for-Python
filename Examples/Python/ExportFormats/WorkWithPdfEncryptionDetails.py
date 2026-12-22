"""Export PDF with encryption and permissions.

Source: Examples/CSharp/ExPdfEncryptionDetails.cs, WorkWithPdfEncryptionDetails.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfEncryptionDetails, PdfEncryptionAlgorithm, PdfPermissions, PdfSaveOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "CreateProject2.mpp")
    details = PdfEncryptionDetails("userPassword", "ownerPassword", PdfEncryptionAlgorithm.RC4_128)
    details.permissions = PdfPermissions.MODIFY_CONTENTS | PdfPermissions.MODIFY_ANNOTATIONS
    print(f"User Password: {details.user_password}")
    print(f"Owner Password: {details.owner_password}")
    print(f"Encryption Algorithm: {details.encryption_algorithm}")
    print(f"Permissions: {details.permissions}")
    options = PdfSaveOptions()
    options.encryption_details = details
    project.save(output_dir / "WorkWithPdfEncryptionDetails_out.pdf", options)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
