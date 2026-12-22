"""Load a password-protected project from a stream.

Source: Examples/CSharp/ExLoadOptions.cs, WorkWithLoadOptionsAndPassword.
"""
from pathlib import Path
from aspose.tasks import LoadOptions, Prj, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    options = LoadOptions()
    options.password = "password"
    with (data_dir / "PasswordProtectedProject.mpp").open("rb") as stream:
        project = Project(stream, options)
        print(project[Prj.NAME])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
