"""Handle a missing or incorrect project password.

Source: Examples/CSharp/ExInvalidPasswordException.cs, HandleInvalidPasswordException.
"""
from pathlib import Path
from aspose.tasks import Prj, Project, TasksReadingException


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    try:
        project = Project(data_dir / "PasswordProtected.mpp")
        print(f"Project Name: {project[Prj.NAME]}")
    except TasksReadingException as error:
        print(error)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
