"""Read resource assignment overtimes.

Source: Examples/CSharp/ExAsn.cs, GetResourceAssignmentOvertimes.
"""
from pathlib import Path
from aspose.tasks import Asn, Project


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "ResourceAssignmentOvertimes.mpp")
    for assignment in project.resource_assignments:
        print(assignment[Asn.OVERTIME_WORK])
        print(assignment[Asn.OVERTIME_COST])
        print(assignment[Asn.REMAINING_WORK])
        print(assignment[Asn.REMAINING_COST])
        print(assignment[Asn.REMAINING_OVERTIME_WORK])
        print(assignment[Asn.REMAINING_OVERTIME_COST])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
