"""Read build version information.

Source: Examples/CSharp/ExBuildVersionInfo.cs, WorkWithBuildVersionInfo.
"""
from pathlib import Path
from aspose.tasks import BuildVersionInfo


def run(output_dir: Path):
    # ExStart
    print(f"Product: {BuildVersionInfo.PRODUCT}")
    print(f"File Version: {BuildVersionInfo.FILE_VERSION}")
    print(f"Assembly Version: {BuildVersionInfo.ASSEMBLY_VERSION}")
    print(f"Assembly Informational Version: {BuildVersionInfo.ASSEMBLY_INFORMATIONAL_VERSION}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
