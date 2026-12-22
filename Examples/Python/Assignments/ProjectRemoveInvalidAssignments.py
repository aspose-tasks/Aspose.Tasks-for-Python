"""Remove invalid resource assignments and recount them.

Source: Examples/CSharp/ExProject.cs, ProjectRemoveInvalidAssignments.
"""
from pathlib import Path
from aspose.tasks import Asn, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ProjectRemoveInvalidAssignments
    project = Project(data_dir / "InvalidResourceAssignments.mpp")
    print(f"Count of invalid assignments (before): {sum(a[Asn.RESOURCE] is None for a in project.resource_assignments)}")
    project.remove_invalid_resource_assignments()
    print(f"Count of invalid assignments (after): {sum(a[Asn.RESOURCE] is None for a in project.resource_assignments)}")
    # ExEnd:ProjectRemoveInvalidAssignments


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
