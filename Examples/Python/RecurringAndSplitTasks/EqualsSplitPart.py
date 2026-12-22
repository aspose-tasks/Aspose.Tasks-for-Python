"""Inspect, compare or hash split task parts.

Source: Examples/CSharp/ExSplitPart.cs, EqualsSplitPart.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Asn, Prj, Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.START_DATE] = datetime(2000, 3, 15, 8)
    project[Prj.FINISH_DATE] = datetime(2000, 3, 21, 17)
    task = project.root_task.children.add("Task")
    task[Tsk.IS_MANUAL] = False
    task[Tsk.START] = datetime(2000, 3, 15, 8)
    task[Tsk.DURATION] = project.get_duration(4)
    assignment = project.resource_assignments.add(task, project.resources.add("Resource"))
    assignment[Asn.START] = datetime(2000, 3, 15, 8)
    assignment[Asn.WORK] = task[Tsk.WORK]
    assignment[Asn.FINISH] = datetime(2000, 3, 19, 17)
    calendar = project[Prj.CALENDAR]
    assignment.timephased_data_from_task_duration(calendar)
    print(assignment[Asn.FINISH])
    assignment.split_task(datetime(2000, 3, 16, 8), datetime(2000, 3, 17, 17), calendar)
    part1, part2 = task.split_parts[0], task.split_parts[1]
    for number, part in enumerate((part1, part2), 1):
        print(f"Split Part {number} Start {part.start} Finish {part.finish}")
    print(f"Are split parts equal: {part1 == part2}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
