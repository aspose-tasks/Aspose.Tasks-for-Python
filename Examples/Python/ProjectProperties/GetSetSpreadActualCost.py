"""Set and read the project's spread actual cost property.

Source: Examples/CSharp/ExPrj.cs, GetSetSpreadActualCost.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.SPREAD_ACTUAL_COST] = True
    print(f"Spread Actual Cost: {project[Prj.SPREAD_ACTUAL_COST]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
