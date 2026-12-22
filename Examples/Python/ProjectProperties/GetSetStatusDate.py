"""Set and read the project's status date property.

Source: Examples/CSharp/ExPrj.cs, GetSetStatusDate.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.STATUS_DATE] = datetime(2020, 4, 19, 8, 0, 0)
    print(f"Status Date: {project[Prj.STATUS_DATE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
