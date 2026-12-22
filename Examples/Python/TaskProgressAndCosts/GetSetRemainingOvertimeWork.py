"""Set and read the task's remaining overtime work property.

Source: Examples/CSharp/ExTsk.cs, GetSetRemainingOvertimeWork.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk, Prj, TimeUnitType


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.WORK_FORMAT] = TimeUnitType.HOUR
    task = project.root_task.children.add("Task")
    task[Tsk.REMAINING_OVERTIME_WORK] = project.get_work(1)
    print(f"Remaining Overtime Work: {task[Tsk.REMAINING_OVERTIME_WORK]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
