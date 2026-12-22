"""Set and read the project's start date property.

Source: Examples/CSharp/ExPrj.cs, GetSetStartDate.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.START_DATE] = datetime(2020, 4, 19, 8, 0, 0)
    print(f"Start Date: {project[Prj.START_DATE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
