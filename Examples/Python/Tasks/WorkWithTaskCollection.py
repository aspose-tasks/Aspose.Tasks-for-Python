"""Create, edit and delete tasks, including recurring tasks.

Source: Examples/CSharp/ExTaskCollection.cs, WorkWithTaskCollection.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import DailyCalendarRepetition, DailyRecurrencePattern, EndByRecurrenceRange, Prj, Project, RecurringTaskParameters, TimeUnitType, Tsk


def run(output_dir: Path):
    # ExStart:WorkWithTaskCollection
    project = Project()
    children = project.root_task.children
    task1 = children.add()
    task1[Tsk.NAME] = "Task 1"
    task3 = children.add("Task 3")
    for task in (task1, task3):
        task[Tsk.START] = datetime(2020, 4, 15, 8)
        task[Tsk.DURATION] = project.get_duration(1, TimeUnitType.DAY)
        task[Tsk.FINISH] = datetime(2020, 4, 15, 17)
    task2 = children.add("Task 2", 2)
    task2[Tsk.START] = datetime(2020, 4, 15, 8)
    task2[Tsk.DURATION] = project.get_duration(1, TimeUnitType.DAY)
    print(f"Count of tasks: {len(children)}")
    for child in children:
        print(f"Parent Project: {project.root_task.parent_project[Prj.NAME]}")
        print(f"Task name: {child[Tsk.NAME]}")
        print(f"Task start: {child[Tsk.START]}")
        print(f"Task duration: {child[Tsk.DURATION]}")
        print(f"Task finish: {child[Tsk.FINISH]}\n")
    children.get_by_id(1)[Tsk.NAME] = "Task 1 (Edited)"
    children.get_by_uid(2)[Tsk.NAME] = "Task 2 (Edited)"
    repetition = DailyCalendarRepetition()
    repetition.repetition_interval = 1
    recurrence_range = EndByRecurrenceRange()
    recurrence_range.start = datetime(2020, 4, 13, 8)
    recurrence_range.finish = datetime(2021, 4, 13, 17)
    pattern = DailyRecurrencePattern()
    pattern.repetition = repetition
    pattern.recurrence_range = recurrence_range
    parameters = RecurringTaskParameters()
    parameters.task_name = "t1"
    parameters.duration = project.get_duration(1, TimeUnitType.DAY)
    parameters.recurrence_pattern = pattern
    recurring = children.add(parameters)
    print(f"Task name: {recurring[Tsk.NAME]}")
    for task in list(children):
        task.delete()
    # ExEnd:WorkWithTaskCollection


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
