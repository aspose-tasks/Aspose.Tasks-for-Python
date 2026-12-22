"""Add, subtract and convert task durations.

Source: Examples/CSharp/ExDuration.cs, WorkWithDurations.
"""
from pathlib import Path
from aspose.tasks import Project, TimeUnitType, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:UpdateDurationOfTasks
    project = Project(data_dir / "TaskDurations.mpp")
    task1 = project.root_task.children.get_by_id(1)
    duration1 = task1[Tsk.DURATION]
    duration1 = duration1.add(project.get_duration(1, TimeUnitType.DAY))
    task1[Tsk.DURATION] = duration1
    print(f"The duration of task 1: {task1[Tsk.DURATION]}")

    task2 = project.root_task.children.get_by_id(2)
    duration2 = task2[Tsk.DURATION]
    print(f"The time unit of duration: {duration2.time_unit}")
    duration2 = duration2.add(1.0)
    task2[Tsk.DURATION] = duration2
    print(f"The duration of task 2: {task2[Tsk.DURATION]}")
    # ExEnd:UpdateDurationOfTasks

    # ExStart:SubtractDurationOfTasks
    project = Project(data_dir / "TaskDurations.mpp")
    task1 = project.root_task.children.get_by_id(1)
    duration1 = task1[Tsk.DURATION].subtract(project.get_duration(1, TimeUnitType.DAY))
    task1[Tsk.DURATION] = duration1
    print(f"The duration of task 1: {task1[Tsk.DURATION]}")

    task2 = project.root_task.children.get_by_id(2)
    duration2 = task2[Tsk.DURATION]
    print(f"The time unit of duration: {duration2.time_unit}")
    task2[Tsk.DURATION] = duration2.subtract(1.0)
    print(f"The duration of task 2: {task2[Tsk.DURATION]}")
    # ExEnd:UpdateDurationOfTasks

    # ExStart:ConvertDurationToTimeSpan
    project = Project(data_dir / "TaskDurations.mpp")
    task = project.root_task.children.get_by_id(1)
    duration = task[Tsk.DURATION]
    print(f"Time span of duration: {duration.time_span}")
    # ExEnd:ConvertDurationToTimeSpan

    # ExStart:ConvertDurationToString
    project = Project(data_dir / "TaskDurations.mpp")
    task = project.root_task.children.get_by_id(1)
    duration = task[Tsk.DURATION]
    print(f"The duration as a string: {duration}")
    # ExEnd:ConvertDurationToString


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
