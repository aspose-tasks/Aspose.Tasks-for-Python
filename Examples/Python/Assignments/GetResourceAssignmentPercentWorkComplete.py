"""Read resource assignment percent work complete.

Source: Examples/CSharp/ExAsn.cs, GetResourceAssignmentPercentWorkComplete.
"""
from pathlib import Path
from aspose.tasks import Asn, Project


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "ResourceAssignmentPercentWorkComplete.mpp")
    for assignment in project.resource_assignments:
        print(assignment[Asn.PERCENT_WORK_COMPLETE])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
