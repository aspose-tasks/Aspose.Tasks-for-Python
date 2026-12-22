"""Use automatic calculation mode.

Source: Examples/CSharp/ExCalculationMode.cs, ApplyCalculationModeAuto.
"""
from pathlib import Path
from datetime import datetime, timedelta

from aspose.tasks import CalculationMode, Prj, Project, TaskLinkType, Tsk


def run(output_dir: Path):
    # ExStart:ApplyCalculationModeAuto
    project = Project()
    project.calculation_mode = CalculationMode.AUTOMATIC
    project[Prj.START_DATE] = datetime(2015, 4, 15)
    task1 = project.root_task.children.add("Task 1")
    task2 = project.root_task.children.add("Task 2")
    project.task_links.add(task1, task2, TaskLinkType.FINISH_TO_START)

    print("Task1 Start + 1 Equals Task2 Start:", task1[Tsk.START] + timedelta(days=1) == task2[Tsk.START])
    print("Task1 Finish + 1 Equals Task2 Finish:", task1[Tsk.FINISH] + timedelta(days=1) == task2[Tsk.FINISH])
    print("RootTask Finish Equals Task2 Finish:", task2[Tsk.FINISH] == project.root_task[Tsk.FINISH])
    print("Project Finish Date Equals Task2 Finish:", task2[Tsk.FINISH] == project[Prj.FINISH_DATE])
    # ExEnd:ApplyCalculationModeAuto


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
