"""Use manual calculation mode.

Source: Examples/CSharp/ExCalculationMode.cs, ApplyCalculationModeManual.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CalculationMode, Prj, Project, TaskLinkType, Tsk


def run(output_dir: Path):
    # ExStart:ApplyCalculationModeManual
    project = Project()
    project.calculation_mode = CalculationMode.MANUAL
    project[Prj.START_DATE] = datetime(2015, 4, 15)
    task1 = project.root_task.children.add("Task 1")
    task2 = project.root_task.children.add("Task 2")

    print("Task1.Id Equals 1:", task1[Tsk.ID] == 1)
    print("Task1 OutlineLevel Equals 1:", task1[Tsk.OUTLINE_LEVEL] == 1)
    print("Task1 Start Equals 15/04/2015 08:00 AM:", task1[Tsk.START] == datetime(2015, 4, 15, 8))
    print("Task1 Finish Equals 15/04/2015 05:00 PM:", task1[Tsk.FINISH] == datetime(2015, 4, 15, 17))
    print("Task1 Duration Equals 1 day:", str(task1[Tsk.DURATION]) == "1 day")
    print("Task2 Start Equals 15/04/2015 08:00 AM:", task2[Tsk.START] == datetime(2015, 4, 15, 8))
    print("Task2 Finish Equals 15/04/2015 05:00 PM:", task2[Tsk.FINISH] == datetime(2015, 4, 15, 17))
    print("Task2 Duration Equals 1 day:", str(task2[Tsk.DURATION]) == "1 day")

    # Linking tasks does not recalculate dates in manual mode.
    project.task_links.add(task1, task2, TaskLinkType.FINISH_TO_START)
    print("Task1 Start Equals Task2 Start:", task1[Tsk.START] == task2[Tsk.START])
    print("Task1 Finish Equals Task2 Finish:", task1[Tsk.FINISH] == task2[Tsk.FINISH])
    # ExEnd:ApplyCalculationModeManual


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
