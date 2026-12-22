"""Read and write task properties.

Source: Examples/CSharp/ExTask.cs, ReadWriteTaskProperties.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    # ExStart:ReadWriteTaskProperties
    project = Project()
    task = project.root_task.children.add()
    task[Tsk.NAME] = "Task1"
    task[Tsk.START] = datetime(2020, 3, 31, 8)
    task[Tsk.FINISH] = datetime(2020, 3, 31, 17)
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    for task in collector.tasks:
        for label, key in (("Id", Tsk.ID), ("Uid", Tsk.UID), ("Name", Tsk.NAME), ("Start", Tsk.START), ("Finish", Tsk.FINISH)):
            print(f"Task {label}: {task[key]}")
    # ExEnd:ReadWriteTaskProperties


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
