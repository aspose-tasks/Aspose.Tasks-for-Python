"""Read resource costs and earned value fields.

Source: Examples/CSharp/ExRsc.cs, GetResourceCosts.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "ResourceCosts.mpp")
    for resource in project.resources:
        if resource[Rsc.NAME] is None:
            continue
        print(resource[Rsc.COST])
        print(resource[Rsc.ACWP])
        print(resource[Rsc.BCWS])
        print(resource[Rsc.BCWP])
        # CV = BCWP - ACWP; SV = BCWP - BCWS.
        print(resource[Rsc.CV])
        print(resource[Rsc.SV])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
