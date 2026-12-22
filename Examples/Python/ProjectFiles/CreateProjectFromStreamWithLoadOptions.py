"""Read a password-protected project.

Source: Examples/CSharp/ExProject.cs, CreateProjectFromStreamWithLoadOptions.
"""
from pathlib import Path
from aspose.tasks import Project, Prj, LoadOptions


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:CreateProjectFromStreamWithLoadOptions
    options = LoadOptions()
    options.password = "password"
    with (data_dir / "PasswordProtectedProject.mpp").open("rb") as stream:
        project = Project(stream, options)
        print(project[Prj.NAME])
    # ExEnd:CreateProjectFromStreamWithLoadOptions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
