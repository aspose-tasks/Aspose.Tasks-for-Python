"""Inspect, compare or hash split task parts.

Source: Examples/CSharp/ExSplitPart.cs, WorkWithSplitPart.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Asn, Prj, Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.START_DATE] = datetime(2000, 3, 15, 8)
    project[Prj.FINISH_DATE] = datetime(2000, 3, 21, 17)
    task = project.root_task.children.add("Task1")
    task[Tsk.IS_MANUAL] = False
    task[Tsk.START] = datetime(2000, 3, 15, 8)
    task[Tsk.DURATION] = project.get_duration(3)
    assignment = project.resource_assignments.add(task, project.resources.add("r1"))
    assignment[Asn.START] = datetime(2000, 3, 15, 8)
    assignment[Asn.WORK] = task[Tsk.WORK]
    assignment[Asn.FINISH] = datetime(2000, 3, 19, 17)
    calendar = project[Prj.CALENDAR]
    assignment.timephased_data_from_task_duration(calendar)
    assignment.split_task(datetime(2000, 3, 16, 8), datetime(2000, 3, 17, 17), calendar)
    print(f"Number of split parts: {len(task.split_parts)}")
    for part in task.split_parts:
        print(f"  Split Part Start: {part.start}\n  Split Part Finish: {part.finish}\n")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
