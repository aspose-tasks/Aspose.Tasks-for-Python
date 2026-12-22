"""Demonstrate assignment actuals properties.

Source: Examples/CSharp/ExAsn.cs, GetSetActualsProperties.
"""
from pathlib import Path
from datetime import datetime
from decimal import Decimal
from aspose.tasks import Asn, Project, TimeUnitType, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task 1")
    task[Tsk.START] = datetime(2000, 1, 3, 8, 0, 0)
    task[Tsk.DURATION] = project.get_duration(8)
    resource = project.resources.add("Resource 1")
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.START] = datetime(2000, 1, 3, 8, 0, 0)
    assignment[Asn.WORK] = project.get_work(8)
    assignment[Asn.FINISH] = datetime(2000, 1, 3, 17, 0, 0)
    assignment[Asn.ACTUAL_START] = datetime(2000, 1, 3, 8, 0, 0)
    assignment[Asn.ACTUAL_WORK] = project.get_duration(8, TimeUnitType.HOUR)
    assignment[Asn.ACTUAL_WORK_PROTECTED] = project.get_duration(8, TimeUnitType.HOUR)
    assignment[Asn.ACTUAL_FINISH] = datetime(2000, 1, 3, 17, 0, 0)
    assignment[Asn.ACTUAL_OVERTIME_WORK] = project.get_work(1)
    assignment[Asn.ACTUAL_OVERTIME_COST] = Decimal("1")
    assignment[Asn.ACTUAL_OVERTIME_WORK_PROTECTED] = project.get_work(1)
    print(f"Start: {assignment[Asn.START]}")
    print(f"Work: {assignment[Asn.WORK]}")
    print(f"Finish: {assignment[Asn.FINISH]}")
    print(f"Actual Start: {assignment[Asn.ACTUAL_START]}")
    print(f"Actual Work: {assignment[Asn.ACTUAL_WORK]}")
    print(f"Actual Work Protected: {assignment[Asn.ACTUAL_WORK_PROTECTED]}")
    print(f"Actual Finish: {assignment[Asn.ACTUAL_FINISH]}")
    print(f"Actual Overtime Work: {assignment[Asn.ACTUAL_OVERTIME_WORK]}")
    print(f"Actual Overtime Cost: {assignment[Asn.ACTUAL_OVERTIME_COST]}")
    print(f"Actual Overtime Work Protected: {assignment[Asn.ACTUAL_OVERTIME_WORK_PROTECTED]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
