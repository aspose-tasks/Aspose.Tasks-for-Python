"""Apply an Aspose.Tasks license from a stream.

Source: Examples/CSharp/ExLicense.cs, ApplyLicenseUsingStream.
"""
from pathlib import Path
import os
from aspose.tasks import License


def run(output_dir: Path):
    # ExStart:ApplyLicenseUsingStream
    path = Path(os.environ.get("ASPOSE_TASKS_LICENSE", "Aspose.Tasks.lic"))
    try:
        with path.open("rb") as stream:
            License().set_license(stream)
    except FileNotFoundError:
        print("The license file is not found.")
    # ExEnd:ApplyLicenseUsingStream


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
