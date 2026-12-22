"""Demonstrate assignment booking type.

Source: Examples/CSharp/ExAsn.cs, GetSetBookingType.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Asn, BookingType, Project, ResourceType, Rsc, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task 1")
    task[Tsk.START] = datetime(2000, 1, 3, 8, 0, 0)
    task[Tsk.DURATION] = project.get_duration(8)
    resource = project.resources.add("Resource 1")
    resource[Rsc.TYPE] = ResourceType.WORK
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.BOOKING_TYPE] = BookingType.PROPOSED
    print(f"Booking Type: {assignment[Asn.BOOKING_TYPE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
