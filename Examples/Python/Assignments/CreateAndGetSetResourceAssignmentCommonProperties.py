"""Read and write assignment properties.

Source: Examples/CSharp/ExResourceAssignment.cs, CreateAndGetSetResourceAssignmentCommonProperties.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Asn, Project, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:CreateAndGetSetResourceAssignmentCommonProperties
    project = Project(data_dir / "BudgetWorkAndCost.mpp")
    task = project.root_task.children.add("Task")
    task[Tsk.START] = datetime(2020, 4, 2, 8)
    task[Tsk.DURATION] = project.get_duration(1)
    task[Tsk.FINISH] = datetime(2020, 4, 2, 17)
    resource = project.resources.add("Resource")
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.START] = datetime(2020, 4, 2, 8)
    assignment[Asn.WORK] = project.get_work(1)
    assignment[Asn.FINISH] = datetime(2020, 4, 2, 17)
    print(assignment[Asn.START])
    print(assignment[Asn.WORK])
    print(assignment[Asn.FINISH])
    # ExEnd:CreateAndGetSetResourceAssignmentCommonProperties


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
