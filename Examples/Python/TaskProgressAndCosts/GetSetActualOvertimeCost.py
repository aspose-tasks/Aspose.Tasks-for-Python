"""Set and read the task's actual overtime cost property.

Source: Examples/CSharp/ExTsk.cs, GetSetActualOvertimeCost.
"""
from pathlib import Path
from decimal import Decimal
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.ACTUAL_OVERTIME_COST] = Decimal("10")
    print(f"Actual Overtime Cost: {task[Tsk.ACTUAL_OVERTIME_COST]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
