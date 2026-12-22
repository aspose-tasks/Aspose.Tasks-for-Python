"""Set and read the project's date format property.

Source: Examples/CSharp/ExPrj.cs, GetSetDateFormat.
"""
from pathlib import Path
from aspose.tasks import Project, Prj, DateFormat


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.DATE_FORMAT] = DateFormat.DATE_DD
    print(f"Date Format: {project[Prj.DATE_FORMAT]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
