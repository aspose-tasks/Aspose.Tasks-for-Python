"""Assign a calendar and inspect task calendars.

Source: Examples/CSharp/ExTsk.cs, ReadWriteTaskCalendar.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "ReadTaskCalendar.mpp")
    task = project.root_task.children.add("Task1")
    calendar = project.calendars.add("TaskCal1")
    task[Tsk.CALENDAR] = calendar
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    for task in collector.tasks:
        calendar = task[Tsk.CALENDAR]
        print(f"Task calendar name: {calendar.name if calendar is not None else 'None'}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
