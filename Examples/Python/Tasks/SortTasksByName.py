"""Sort tasks by name using a Python key.

Source: Examples/CSharp/ExTask.cs, SortTasksByName.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:SortTasksByName
    project = Project(data_dir / "project-sort.mpp")
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)

    def name_key(task):
        if task is None:
            return (0, "")
        name = task[Tsk.NAME]
        # Empty names go last, like the source comparer.
        return (1, name) if name else (2, "")

    for task in sorted(collector.tasks, key=name_key):
        print(task)
    # ExEnd:SortTasksByName


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
