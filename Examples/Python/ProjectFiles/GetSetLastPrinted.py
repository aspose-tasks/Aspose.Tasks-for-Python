"""Set and read the project's last printed property.

Source: Examples/CSharp/ExPrj.cs, GetSetLastPrinted.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.LAST_PRINTED] = datetime(2020, 4, 10, 13, 0, 0)
    print(f"Last Printed: {project[Prj.LAST_PRINTED]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
