"""Set and read the task's fixed cost accrual property.

Source: Examples/CSharp/ExTsk.cs, GetSetFixedCostAccrual.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk, CostAccrualType


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.FIXED_COST_ACCRUAL] = CostAccrualType.PRORATED
    print(f"Fixed Cost Accrual: {task[Tsk.FIXED_COST_ACCRUAL]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
