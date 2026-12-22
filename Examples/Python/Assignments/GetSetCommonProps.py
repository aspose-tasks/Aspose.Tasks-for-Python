"""Demonstrate assignment common props.

Source: Examples/CSharp/ExAsn.cs, GetSetCommonProps.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Asn, Prj, Project, ResourceType, Rsc, TimeUnitType, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.WORK_FORMAT] = TimeUnitType.DAY
    task = project.root_task.children.add("Task 1")
    task[Tsk.START] = datetime(2000, 1, 3, 8, 0, 0)
    task[Tsk.DURATION] = project.get_duration(8)
    resource = project.resources.add("Resource 1")
    resource[Rsc.TYPE] = ResourceType.WORK
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.START] = datetime(2020, 4, 9, 8, 0, 0)
    assignment[Asn.WORK] = project.get_work(1)
    assignment[Asn.FINISH] = datetime(2020, 4, 9, 17, 0, 0)
    assignment[Asn.UNITS] = 1
    assignment[Asn.PEAK_UNITS] = 1
    print(f"Start: {assignment[Asn.START]}")
    print(f"Work: {assignment[Asn.WORK]}")
    print(f"Finish: {assignment[Asn.FINISH]}")
    print(f"Units: {assignment[Asn.UNITS]}")
    print(f"Peak Units: {assignment[Asn.PEAK_UNITS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
