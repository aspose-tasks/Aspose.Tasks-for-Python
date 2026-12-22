"""Filter the task tree using a Python condition.

Source: Examples/CSharp/ExTaskUtils.cs, WorkWithFilter.
"""
from pathlib import Path
from datetime import timedelta

from aspose.tasks import Project, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    class FilterByDuration:
        def __init__(self, days):
            self.days = days

        def check(self, task):
            return task[Tsk.DURATION].time_span >= timedelta(hours=self.days * 8)

    project = Project(data_dir / "Project2.mpp")
    task = TaskUtils.filter(project.root_task, FilterByDuration(2))
    collector = ChildTasksCollector()
    TaskUtils.apply(task, collector, 0)
    for item in collector.tasks:
        print(f"Name: {item[Tsk.NAME]} Duration: {item[Tsk.DURATION].time_span}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
