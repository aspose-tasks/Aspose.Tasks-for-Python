"""Set and read the project's actuals in sync property.

Source: Examples/CSharp/ExPrj.cs, GetSetActualsInSync.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.ACTUALS_IN_SYNC] = True
    print(f"Actuals In Sync: {project[Prj.ACTUALS_IN_SYNC]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
