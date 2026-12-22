"""Accrue resource costs at the end of a task.

Source: Examples/CSharp/ExCostAccrualType.cs, WorkWithCostAccrualType.
"""
from pathlib import Path
from aspose.tasks import CostAccrualType, Project, Rsc


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project2.mpp")
    resource = project.resources.get_by_id(1)
    # Costs are not accrued until the remaining work is zero.
    resource[Rsc.ACCRUE_AT] = CostAccrualType.END
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
