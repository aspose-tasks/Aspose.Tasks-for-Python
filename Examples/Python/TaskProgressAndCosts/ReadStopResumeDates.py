"""Read stop and resume dates.

Source: Examples/CSharp/ExTsk.cs, ReadStopResumeDates.
"""
from pathlib import Path
from datetime import date
from aspose.tasks import Project, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "StopResumeDates.mpp")
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    for task in collector.tasks:
        for label, field in (("Stop", Tsk.STOP), ("Resume", Tsk.RESUME)):
            value = task[field].date()
            print(f"{label}: {'NA' if value == date(2000, 1, 1) else value}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
