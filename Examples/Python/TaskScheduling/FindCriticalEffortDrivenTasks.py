"""Identify critical and effort-driven tasks.

Source: Examples/CSharp/ExTsk.cs, FindCriticalEffortDrivenTasks.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "CriticalEffortDrivenTasks.mpp")
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    for task in collector.tasks:
        print(f"{task[Tsk.NAME]} : {'EffortDriven' if task[Tsk.IS_EFFORT_DRIVEN] else 'Non-EffortDriven'}")
        print(f"{task[Tsk.NAME]} : {'Critical' if task[Tsk.IS_CRITICAL] else 'Non-Critical'}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
