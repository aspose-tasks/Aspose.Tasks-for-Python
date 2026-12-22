"""Collect all descendant tasks as a flat sequence.

Source: Examples/CSharp/ExChildTasksCollector.cs, WorkWithChildTasksCollector.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadParentChildTasks
    project = Project(data_dir / "ParentChildTasks.mpp")
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    for task in collector.tasks:
        print(task[Tsk.NAME])
    # ExEnd:ReadParentChildTasks


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
