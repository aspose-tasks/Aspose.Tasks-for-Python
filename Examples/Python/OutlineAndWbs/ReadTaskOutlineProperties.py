"""Read task outline levels and numbers.

Source: Examples/CSharp/ExTsk.cs, ReadTaskOutlineProperties.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "TaskOutlineProperties.mpp")
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    for task in collector.tasks:
        print(f"{task[Tsk.NAME]} - Outline Level : {task[Tsk.OUTLINE_LEVEL]}")
        print(f"{task[Tsk.NAME]} - Outline Number : {task[Tsk.OUTLINE_NUMBER]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
