"""Read budget work and cost for tasks, resources and assignments.

Source: Examples/CSharp/ExAsn.cs, ReadBudgetWorkAndCost.
"""
from pathlib import Path
from aspose.tasks import Asn, Project, ResourceType, Rsc, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "BudgetWorkAndCost.mpp")
    print(f"projSummary.BudgetWork = {project.root_task[Tsk.BUDGET_WORK]}")
    print(f"projSummary.BudgetCost = {project.root_task[Tsk.BUDGET_COST]}")
    resource = project.resources.get_by_uid(6)
    print(f"Resource BudgetWork = {resource[Rsc.BUDGET_WORK]}")
    resource = project.resources.get_by_uid(7)
    print(f"Resource BudgetCost = {resource[Rsc.BUDGET_COST]}")
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    for task in collector.tasks:
        for assignment in task.assignments:
            resource = assignment[Asn.RESOURCE]
            if resource is None:
                continue
            if resource[Rsc.TYPE] == ResourceType.WORK:
                print(f"Assignment BudgetWork = {assignment[Asn.BUDGET_WORK]}")
            else:
                print(f"Assignment BudgetCost = {assignment[Asn.BUDGET_COST]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
