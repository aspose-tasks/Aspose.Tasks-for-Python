"""Read resource assignment costs.

Source: Examples/CSharp/ExAsn.cs, GetResourceAssignmentCosts.
"""
from pathlib import Path
from aspose.tasks import Asn, Project


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "ResourceAssignmentCosts.mpp")
    for assignment in project.resource_assignments:
        print(assignment[Asn.COST])
        print(assignment[Asn.ACWP])
        print(assignment[Asn.CV])
        print(assignment[Asn.BCWP])
        print(assignment[Asn.BCWS])
        print(assignment[Asn.SV])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
