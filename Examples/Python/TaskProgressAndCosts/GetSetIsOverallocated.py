"""Inspect task, resource and assignment overallocation.

Source: Examples/CSharp/ExTsk.cs, GetSetIsOverallocated.
"""
from pathlib import Path
from datetime import timedelta
from aspose.tasks import Asn, CalculationMode, Project, Rsc, TaskType, TimeUnitType, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task1 = project.root_task.children.add("Task1")
    task2 = project.root_task.children.add("Task2")
    resource1 = project.resources.add("Resource1")
    resource2 = project.resources.add("Resource2")
    project.calculation_mode = CalculationMode.NONE
    task1[Tsk.TYPE] = TaskType.FIXED_DURATION
    assignment11 = project.resource_assignments.add(task1, resource1)
    assignment11[Asn.WORK] = project.get_duration(9, TimeUnitType.HOUR)
    assignment11[Asn.START] = task1[Tsk.START]
    assignment11[Asn.FINISH] = task1[Tsk.START] + timedelta(hours=9)
    task1[Tsk.DURATION] = project.get_duration(8, TimeUnitType.HOUR)
    task1[Tsk.WORK] = project.get_duration(9, TimeUnitType.HOUR)
    assignment21 = project.resource_assignments.add(task2, resource1)
    assignment22 = project.resource_assignments.add(task2, resource2)
    assignment21[Asn.WORK] = project.get_duration(1, TimeUnitType.HOUR)
    project.calculation_mode = CalculationMode.AUTOMATIC
    project.recalculate()
    print(f"Task1: Is Overallocated: {task1[Tsk.IS_OVERALLOCATED]}")
    print(f"Task2: Is Overallocated: {task2[Tsk.IS_OVERALLOCATED]}")
    print(f"Task1: Has Overallocated Resource: {task1[Tsk.HAS_OVERALLOCATED_RESOURCE]}")
    print(f"Task2: Has Overallocated Resource: {task2[Tsk.HAS_OVERALLOCATED_RESOURCE]}")
    print(f"Resource1: Is Overallocated: {resource1[Rsc.OVERALLOCATED]}")
    print(f"Resource2: Is Overallocated: {resource2[Rsc.OVERALLOCATED]}")
    print(f"Assignment11: Is Overallocated: {assignment11[Asn.OVERALLOCATED]}")
    print(f"Assignment21: Is Overallocated: {assignment21[Asn.OVERALLOCATED]}")
    print(f"Assignment22: Is Overallocated: {assignment22[Asn.OVERALLOCATED]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
