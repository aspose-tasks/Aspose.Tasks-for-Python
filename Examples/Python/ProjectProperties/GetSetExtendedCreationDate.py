"""Set and read the project's extended creation date property.

Source: Examples/CSharp/ExPrj.cs, GetSetExtendedCreationDate.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.EXTENDED_CREATION_DATE] = datetime(2020, 4, 10, 9, 0, 0)
    print(f"Extended Creation Date: {project[Prj.EXTENDED_CREATION_DATE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
