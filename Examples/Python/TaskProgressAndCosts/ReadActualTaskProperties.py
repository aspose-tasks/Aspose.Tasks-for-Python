"""Read actual task dates, duration and cost.

Source: Examples/CSharp/ExTsk.cs, ReadActualTaskProperties.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "ActualTaskProperties.mpp")
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    for task in collector.tasks:
        print(f"Task Name : {task[Tsk.NAME]}")
        print(f"Actual Start: {task[Tsk.ACTUAL_START].date()}")
        print(f"Actual Finish: {task[Tsk.ACTUAL_FINISH].date()}")
        hours = int(task[Tsk.ACTUAL_DURATION].time_span.total_seconds() / 3600)
        print(f"Actual Duration: {hours % 24 if hours >= 0 else -((-hours) % 24)}")
        print(f"Actual Cost: {task[Tsk.ACTUAL_COST]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
