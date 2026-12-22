"""Read a password-protected project.

Source: Examples/CSharp/ExProject.cs, ReadingPasswordProtectedProjectFile2.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadingPasswordProtectedProjectFile2
    with (data_dir / "PasswordProtectedProject.mpp").open("rb") as stream:
        project = Project(stream, "password")
        print(project[Prj.NAME])
    # ExEnd:ReadingPasswordProtectedProjectFile2


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
