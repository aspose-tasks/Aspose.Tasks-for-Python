"""Demonstrate assignment costs properties.

Source: Examples/CSharp/ExAsn.cs, GetSetCostsProperties.
"""
from pathlib import Path
from datetime import datetime
from decimal import Decimal
from aspose.tasks import Asn, Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task 1")
    task[Tsk.START] = datetime(2000, 1, 3, 8, 0, 0)
    task[Tsk.DURATION] = project.get_duration(8)
    resource = project.resources.add("Resource 1")
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.START] = datetime(2000, 1, 3, 8, 0, 0)
    assignment[Asn.COST] = Decimal("10")
    assignment[Asn.FINISH] = datetime(2000, 1, 3, 17, 0, 0)
    assignment[Asn.ACTUAL_START] = datetime(2000, 1, 3, 8, 0, 0)
    assignment[Asn.ACTUAL_COST] = Decimal("10")
    assignment[Asn.ACTUAL_FINISH] = datetime(2000, 1, 3, 17, 0, 0)
    print(f"Start: {assignment[Asn.START]}")
    print(f"Cost: {assignment[Asn.COST]}")
    print(f"Finish: {assignment[Asn.FINISH]}")
    print(f"Actual Start: {assignment[Asn.ACTUAL_START]}")
    print(f"Actual Cost: {assignment[Asn.ACTUAL_COST]}")
    print(f"Actual Finish: {assignment[Asn.ACTUAL_FINISH]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
