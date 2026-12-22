"""Identify estimated tasks and milestones.

Source: Examples/CSharp/ExTsk.cs, FindEstimatedMilestoneTasks.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    for task in collector.tasks:
        print(f"{task[Tsk.NAME]} : {'Estimated' if task[Tsk.IS_ESTIMATED] else 'Non-Estimated'}")
        print(f"{task[Tsk.NAME]} : {'Milestone' if task[Tsk.IS_MILESTONE] else 'Non-Milestone'}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
