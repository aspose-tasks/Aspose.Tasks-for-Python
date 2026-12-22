"""Read resource assignment variance.

Source: Examples/CSharp/ExAsn.cs, GetResourceAssignmentVariance.
"""
from pathlib import Path
from aspose.tasks import Asn, Project


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "ResourceAssignmentVariance.mpp")
    for assignment in project.resource_assignments:
        print(assignment[Asn.WORK_VARIANCE])
        print(assignment[Asn.COST_VARIANCE])
        print(assignment[Asn.START_VARIANCE])
        print(assignment[Asn.FINISH_VARIANCE])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
