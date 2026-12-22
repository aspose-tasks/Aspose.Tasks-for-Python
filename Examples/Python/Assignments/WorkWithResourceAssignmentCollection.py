"""Create and inspect resource assignments.

Source: Examples/CSharp/ExResourceAssignmentCollection.cs, WorkWithResourceAssignmentCollection.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Asn, Prj, Project, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithResourceAssignmentCollection
    project = Project(data_dir / "TemplateResource2010.mpp")
    task = project.root_task.children.add("Task 1")
    resource = project.resources.add("Resource 1")
    assignments = project.resource_assignments
    for assignment in (
        assignments.add(task, resource),
        assignments.add(task, resource, 1.0),
        assignments.add(task, resource),
    ):
        assignment[Asn.START] = datetime(2019, 9, 23, 9)
        assignment[Asn.WORK] = project.get_work(40)
        assignment[Asn.FINISH] = datetime(2019, 9, 27, 18)
    print(f"Print assignments for the project: {assignments.parent_project[Prj.NAME]}")
    print(f"Resource assignment count: {len(assignments)}")
    for assignment in assignments:
        print(f"Task Name: {assignment[Asn.TASK][Tsk.NAME]}")
        print(f"Uid: {assignment[Asn.UID]}")
        print(f"Start: {assignment[Asn.START]}")
        print(f"Work: {assignment[Asn.WORK]}")
        print(f"Finish: {assignment[Asn.FINISH]}")
    assignment_by_uid = assignments.get_by_uid(2)
    print(f"Assignment By Uid Start: {assignment_by_uid[Asn.START]}")
    for assignment in list(assignments):
        print(assignment)
    # ExEnd:WorkWithResourceAssignmentCollection


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
