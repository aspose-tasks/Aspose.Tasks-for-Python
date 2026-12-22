"""Read the percentage of completed work for resources.

Source: Examples/CSharp/ExRsc.cs, GetResourcePercentWorkComplete.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "ResourcePercentWorkComplete.mpp")
    for resource in project.resources:
        if resource[Rsc.NAME] is not None:
            print(resource[Rsc.PERCENT_WORK_COMPLETE])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
