"""Set and read the project's duration format property.

Source: Examples/CSharp/ExPrj.cs, GetSetDurationFormat.
"""
from pathlib import Path
from aspose.tasks import Project, Prj, TimeUnitType


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.DURATION_FORMAT] = TimeUnitType.DAY
    print(f"Duration Format: {project[Prj.DURATION_FORMAT]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
