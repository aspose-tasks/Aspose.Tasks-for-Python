"""Save a password-protected MPP project.

Source: Examples/CSharp/ExProject.cs, WritingPasswordProtectedProjectFile.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError
from aspose.tasks.saving import MPPSaveOptions


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:WritingPasswordProtectedProjectFile
        project = Project(data_dir / "Project1.mpp")
        options = MPPSaveOptions()
        options.protection_password = "password!234"
        project.save(output_dir / "PasswordProtected.mpp", options)
        # ExEnd:WritingPasswordProtectedProjectFile
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
