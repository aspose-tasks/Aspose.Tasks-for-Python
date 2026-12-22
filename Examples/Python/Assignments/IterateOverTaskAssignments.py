"""Iterate over task assignments.

Source: Examples/CSharp/ExTask.cs, IterateOverTaskAssignments.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:IterateOverTaskAssignments
    project = Project(data_dir / "BudgetWorkAndCost.mpp")
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    for task in collector.tasks:
        for assignment in task.assignments:
            print(assignment)
    # ExEnd:IterateOverTaskAssignments


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
