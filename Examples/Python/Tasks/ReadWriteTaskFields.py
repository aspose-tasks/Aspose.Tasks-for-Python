"""Set and read basic task properties.

Source: Examples/CSharp/ExTsk.cs, ReadWriteTaskProperties.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add()
    task[Tsk.NAME] = "Task1"
    task[Tsk.START] = datetime(2020, 3, 31, 8)
    task[Tsk.FINISH] = datetime(2020, 3, 31, 17)
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    for task in collector.tasks:
        print(f"Task Id: {task[Tsk.ID]}")
        print(f"Task Uid: {task[Tsk.UID]}")
        print(f"Task Name: {task[Tsk.NAME]}")
        print(f"Task Start: {task[Tsk.START]}")
        print(f"Task Finish: {task[Tsk.FINISH]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
