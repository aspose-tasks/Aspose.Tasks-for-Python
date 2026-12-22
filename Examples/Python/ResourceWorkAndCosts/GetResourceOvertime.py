"""Read overtime-related resource properties.

Source: Examples/CSharp/ExRsc.cs, GetResourceOvertime.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "ResourceOvertime.mpp")
    for resource in project.resources:
        if resource[Rsc.NAME] is None:
            continue
        print(resource[Rsc.OVERTIME_COST])
        print(resource[Rsc.OVERTIME_WORK])
        print(resource[Rsc.OVERTIME_RATE_FORMAT])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
