"""Configure and inspect PDF digital signature details.

Source: Examples/CSharp/ExPdfDigitalSignatureDetails.cs, WorkWithPdfDigitalSignatureDetails.
"""
import os
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions, PdfDigitalSignatureDetails, PdfDigitalSignatureHashAlgorithm, PdfCompliance
from aspose.tasks.visualization import PresentationFormat


def run(output_dir: Path):
    # ExStart:WorkWithPdfDigitalSignatureDetails
    certificate_path = os.environ.get("ASPOSE_TASKS_SIGNING_CERTIFICATE")
    if not certificate_path:
        print("Manual example: a signing certificate with a private key is required.")
        return
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # The Python API projects X509Certificate2 as encoded certificate bytes.
    certificate = bytearray(Path(certificate_path).read_bytes())
    project = Project(data_dir / "CreateProject2.mpp")
    options = PdfSaveOptions()
    details = PdfDigitalSignatureDetails(certificate, "reason", "location", datetime(2019, 1, 1), PdfDigitalSignatureHashAlgorithm.SHA1)
    print(f"Certificate: {len(details.certificate)} encoded bytes")
    print(f"Reason: {details.reason}")
    print(f"Location: {details.location}")
    print(f"Signature Date: {details.signature_date}")
    print(f"Hash Algorithm: {details.hash_algorithm}")
    options.digital_signature_details = details
    project.save(output_dir / "WorkWithPdfEncryptionDetails_out.pdf", options)
    # ExEnd:WorkWithPdfDigitalSignatureDetails


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
