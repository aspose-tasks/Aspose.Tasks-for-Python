"""Read task and summary cost fields.

Source: Examples/CSharp/ExTsk.cs, ReadTaskCosts.
"""
from pathlib import Path
from decimal import Decimal
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.COST] = Decimal("800")
    for field in (Tsk.REMAINING_COST, Tsk.FIXED_COST, Tsk.COST_VARIANCE):
        print(task[field])
    for field in (Tsk.COST, Tsk.FIXED_COST, Tsk.REMAINING_COST, Tsk.COST_VARIANCE):
        print(project.root_task[field])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
