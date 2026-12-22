"""Set and read the task's actual overtime work protected property.

Source: Examples/CSharp/ExTsk.cs, GetSetActualOvertimeWorkProtected.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk, Prj, TimeUnitType


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.WORK_FORMAT] = TimeUnitType.DAY
    task = project.root_task.children.add("Task")
    task[Tsk.ACTUAL_OVERTIME_WORK_PROTECTED] = project.get_work(1)
    print(f"Actual Overtime Work Protected: {task[Tsk.ACTUAL_OVERTIME_WORK_PROTECTED]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
