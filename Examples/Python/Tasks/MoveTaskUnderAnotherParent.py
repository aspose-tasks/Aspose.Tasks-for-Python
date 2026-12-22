"""Move a task under another parent.

Source: Examples/CSharp/ExTaskCollection.cs, MoveTaskUnderAnotherParent.
"""
from pathlib import Path
from aspose.tasks import CalculationMode, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:MoveTaskUnderAnotherParent
    project = Project(data_dir / "MoveTask.mpp")
    project.calculation_mode = CalculationMode.AUTOMATIC
    task = project.root_task.children.get_by_uid(6)
    parent = project.root_task.children.get_by_uid(3)
    parent.children.append(task)
    # ExEnd:MoveTaskUnderAnotherParent


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
