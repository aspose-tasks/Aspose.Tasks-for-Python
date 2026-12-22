"""Read task costs and earned value fields.

Source: Examples/CSharp/ExTsk.cs, GetTaskCosts.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "ResourceAssignmentCosts.mpp")
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    for task in collector.tasks:
        for label, field in (("Cost", Tsk.COST), ("ACWP", Tsk.ACWP), ("BCWP", Tsk.BCWP),
                             ("BCWS", Tsk.BCWS), ("CV", Tsk.CV)):
            print(f"{label}: {task[field]}")
        print()
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
