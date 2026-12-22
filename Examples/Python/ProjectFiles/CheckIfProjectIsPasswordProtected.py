"""Check whether a file is password protected.

Source: Examples/CSharp/ExProject.cs, CheckIfProjectIsPasswordProtected.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:CheckIfProjectIsPasswordProtected
    info = Project.get_project_file_info(data_dir / "PasswordProtected.mpp")
    print(f"Is file password protected?: {info.is_password_protected}")
    # ExEnd:CheckIfProjectIsPasswordProtected


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
