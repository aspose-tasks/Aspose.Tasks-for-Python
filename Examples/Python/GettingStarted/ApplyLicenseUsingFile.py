"""Apply an Aspose.Tasks license from a filename.

Source: Examples/CSharp/ExLicense.cs, ApplyLicenseUsingFile.
"""
from pathlib import Path
import os
from aspose.tasks import License


def run(output_dir: Path):
    # ExStart:ApplyLicenseUsingFile
    path = os.environ.get("ASPOSE_TASKS_LICENSE", "Aspose.Tasks.lic")
    try:
        License().set_license(path)
    except RuntimeError as error:
        if "Cannot find license" not in str(error):
            raise
        print("The license file is not found.")
    # ExEnd:ApplyLicenseUsingFile


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
