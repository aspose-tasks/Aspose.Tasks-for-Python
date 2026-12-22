"""Compare automatic and manually specified assignment costs.

Source: Examples/CSharp/ExAsn.cs, SetResourceAssignmentCosts.
"""
from pathlib import Path
from datetime import timedelta
from decimal import Decimal
from aspose.tasks import Asn, Prj, Project, Rsc, TimeUnitType, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("New task")
    task[Tsk.DURATION] = project.get_duration(timedelta(hours=15), TimeUnitType.DAY)
    resource = project.resources.add("Resource")
    resource[Rsc.STANDARD_RATE] = Decimal("10")
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.WORK] = project.get_duration(timedelta(hours=12), TimeUnitType.DAY)
    assignment[Asn.ACTUAL_WORK] = project.get_duration(timedelta(hours=3), TimeUnitType.DAY)
    print("Now assignment's cost are auto calculated:")
    print(f"Actual Cost: {assignment[Asn.ACTUAL_COST]}")
    print(f"Remaining Cost: {assignment[Asn.REMAINING_COST]}")
    print(f"Cost: {assignment[Asn.COST]}")
    project[Prj.AUTO_CALCULATE_ASSIGNMENT_COSTS] = False
    assignment[Asn.ACTUAL_COST] = Decimal("123")
    assignment[Asn.REMAINING_COST] = Decimal("456")
    assignment[Asn.COST] = Decimal("555")
    print("Now auto calculation of assignment's cost is turned off.")
    print(f"Actual Cost: {assignment[Asn.ACTUAL_COST]}")
    print(f"Remaining Cost: {assignment[Asn.REMAINING_COST]}")
    print(f"Cost: {assignment[Asn.COST]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
