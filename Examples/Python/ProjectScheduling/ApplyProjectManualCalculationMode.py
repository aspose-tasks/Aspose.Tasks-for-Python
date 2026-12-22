"""Demonstrate manual calculation mode.

Source: Examples/CSharp/ExProject.cs, ApplyCalculationModeManual.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project, CalculationMode, Prj, Tsk, TaskLinkType


def run(output_dir: Path):
    # ExStart:ApplyCalculationModeManual
    project = Project()
    project.calculation_mode = CalculationMode.MANUAL
    project[Prj.START_DATE] = datetime(2015, 4, 15)
    task1 = project.root_task.children.add("Task 1")
    task2 = project.root_task.children.add("Task 2")
    print(f"Task1.Id Equals 1: {task1[Tsk.ID] == 1}")
    print(f"Task1 OutlineLevel Equals 1: {task1[Tsk.OUTLINE_LEVEL] == 1}")
    for i, task in enumerate((task1, task2), 1):
        print(f"Task{i} Start Equals 15/04/2015 08:00 AM: {task[Tsk.START] == datetime(2015, 4, 15, 8)}")
        print(f"Task{i} Finish Equals 15/04/2015 05:00 PM: {task[Tsk.FINISH] == datetime(2015, 4, 15, 17)}")
        print(f"Task{i} Duration Equals 1 day: {str(task[Tsk.DURATION]) == '1 day'}")
    project.task_links.add(task1, task2, TaskLinkType.FINISH_TO_START)
    print(f"Task1 Start Equals Task2 Start: {task1[Tsk.START] == task2[Tsk.START]}")
    print(f"Task1 Finish Equals Task2 Finish: {task1[Tsk.FINISH] == task2[Tsk.FINISH]}")
    # ExEnd:ApplyCalculationModeManual


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
