"""Disable project calculation.

Source: Examples/CSharp/ExCalculationMode.cs, ApplyCalculationModeNone.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CalculationMode, Project, TimeUnitType, Tsk


def run(output_dir: Path):
    # ExStart:ApplyCalculationModeNone
    project = Project()
    project.calculation_mode = CalculationMode.NONE
    task = project.root_task.children.add("Task")

    print("Task.Id Equals 0:", task[Tsk.ID] == 0)
    print("Task.OutlineLevel Equals 0:", task[Tsk.OUTLINE_LEVEL] == 0)
    print("Task Start Equals datetime.min:", task[Tsk.START] == datetime.min)
    print("Task Finish Equals datetime.min:", task[Tsk.FINISH] == datetime.min)
    print("Task Duration Equals 0 mins:", str(task[Tsk.DURATION]) == "0 mins")

    task[Tsk.DURATION] = project.get_duration(2, TimeUnitType.DAY)
    print("Task Duration Equals 2 days:", str(task[Tsk.DURATION]) == "2 days")
    print("Task Start Equals datetime.min:", task[Tsk.START] == datetime.min)
    print("Task Finish Equals datetime.min:", task[Tsk.FINISH] == datetime.min)
    # ExEnd:ApplyCalculationModeNone


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
