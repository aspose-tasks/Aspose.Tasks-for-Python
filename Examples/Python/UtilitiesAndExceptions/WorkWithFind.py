"""Filter tasks by name as in the original example.

Source: Examples/CSharp/ExTaskUtils.cs, WorkWithFind.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    class FindByName:
        def __init__(self, name):
            self.name = name

        def check(self, task):
            return task[Tsk.NAME] == self.name

    project = Project(data_dir / "Project2.mpp")
    # The source example uses Filter, which preserves the matching task tree.
    task = TaskUtils.filter(project.root_task, FindByName("Task8"))
    collector = ChildTasksCollector()
    TaskUtils.apply(task, collector, 0)
    for item in collector.tasks:
        print(f"Name: {item[Tsk.NAME]} Duration: {item[Tsk.DURATION].time_span}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
