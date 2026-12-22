"""Split a task using timephased assignment data.

Source: Examples/CSharp/ExResourceAssignment.cs, CreateSplittedTasks.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Asn, Prj, Project, Tsk, WorkContourType
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:CreateSplittedTasks
    project = Project()
    calendar = project[Prj.CALENDAR]
    project[Prj.START_DATE] = datetime(2000, 3, 15, 8)
    project[Prj.FINISH_DATE] = datetime(2000, 4, 21, 17)
    task = project.root_task.children.add("Task1")
    task[Tsk.DURATION] = project.get_duration(3)
    assignment = project.resource_assignments.add(task, None)
    assignment.timephased_data_from_task_duration(calendar)
    for day in (16, 18):
        assignment.split_task(datetime(2000, 3, day, 8), datetime(2000, 3, day, 17), calendar)
    assignment[Asn.WORK_CONTOUR] = WorkContourType.CONTOURED
    project.save(output_dir / "CreateSplitTasks_out.xml", SaveFileFormat.XML)
    # ExEnd:CreateSplittedTasks


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
