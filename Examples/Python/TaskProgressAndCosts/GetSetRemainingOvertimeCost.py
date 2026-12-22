"""Set and read the task's remaining overtime cost property.

Source: Examples/CSharp/ExTsk.cs, GetSetRemainingOvertimeCost.
"""
from pathlib import Path
from decimal import Decimal
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.REMAINING_OVERTIME_COST] = Decimal("2")
    print(f"Remaining Overtime Cost: {task[Tsk.REMAINING_OVERTIME_COST]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
