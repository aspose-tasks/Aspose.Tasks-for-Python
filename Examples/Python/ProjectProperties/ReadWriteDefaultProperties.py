"""Set default scheduling, task and resource properties.

Source: Examples/CSharp/ExPrj.cs, ReadWriteDefaultProperties.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import CostAccrualType, EarnedValueMethodType, Project, Prj, TaskType


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "DefaultProperties.mpp")
    project[Prj.SCHEDULE_FROM_START] = True
    project[Prj.START_DATE] = datetime.now()
    project[Prj.DEFAULT_START_TIME] = project[Prj.START_DATE]
    project[Prj.DEFAULT_TASK_TYPE] = TaskType.FIXED_DURATION
    project[Prj.DEFAULT_STANDARD_RATE] = 15
    project[Prj.DEFAULT_OVERTIME_RATE] = 12
    project[Prj.DEFAULT_TASK_EV_METHOD] = EarnedValueMethodType.PERCENT_COMPLETE
    project[Prj.DEFAULT_FIXED_COST_ACCRUAL] = CostAccrualType.PRORATED
    print(f"New Task Default Start: {project[Prj.DEFAULT_START_TIME].date()}")
    print(f"New Task Default Type: {project[Prj.DEFAULT_TASK_TYPE]}")
    print(f"Resource Default Standard Rate: {project[Prj.DEFAULT_STANDARD_RATE]}")
    print(f"Resource Default Overtime Rate: {project[Prj.DEFAULT_OVERTIME_RATE]}")
    print(f"Default Task EV Method: {project[Prj.DEFAULT_TASK_EV_METHOD]}")
    print(f"Default Cost Accrual: {project[Prj.DEFAULT_FIXED_COST_ACCRUAL]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
