"""Read assignments of each resource.

Source: Examples/CSharp/ExResource.cs, ReadAssignmentsOfResource.
"""
from pathlib import Path
from aspose.tasks import Asn, Project, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadBudgetWorkAndCost
    project = Project(data_dir / "BudgetWorkAndCost.mpp")
    for resource in project.resources:
        for assignment in resource.assignments:
            print(f"Assignment UID: {assignment[Asn.UID]}")
            print(f"Assignment's task name: {assignment[Asn.TASK][Tsk.NAME]}")
    # ExEnd:ReadBudgetWorkAndCost


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
