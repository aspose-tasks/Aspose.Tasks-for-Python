"""Demonstrate assignment assignment owner and guid.

Source: Examples/CSharp/ExAsn.cs, GetSetAssignmentOwnerAndGuid.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Asn, Project, ResourceType, Rsc, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task 1")
    task[Tsk.START] = datetime(2000, 1, 3, 8, 0, 0)
    task[Tsk.DURATION] = project.get_duration(8)
    resource = project.resources.add("Resource 1")
    resource[Rsc.TYPE] = ResourceType.WORK
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.ASSIGNMENT_OWNER] = "Assignment Owner"
    assignment[Asn.ASSIGNMENT_OWNER_GUID] = "1d440f0c-7839-4802-af5f-4bb30e8b75ab"
    print(f"Assignment Owner: {assignment[Asn.ASSIGNMENT_OWNER]}")
    print(f"Assignment Owner GUID: {assignment[Asn.ASSIGNMENT_OWNER_GUID]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
