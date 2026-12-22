"""Set and read the project's spread percent complete property.

Source: Examples/CSharp/ExPrj.cs, GetSetSpreadPercentComplete.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.SPREAD_PERCENT_COMPLETE] = True
    print(f"Spread Percent Complete: {project[Prj.SPREAD_PERCENT_COMPLETE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
