"""Move a task before a sibling by its ID.

Source: Examples/CSharp/ExTask.cs, MoveTaskUnderSameParent.
"""
from pathlib import Path
from aspose.tasks import OperationNotSupportedError, Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:MoveTaskUnderSameParent
        project = Project(data_dir / "MoveTask.mpp")
        task = project.root_task.children.get_by_id(5)
        task.move_to_sibling(3)
        # Alternatively, move the task to the end of the collection:
        # task.move_to_sibling(-1)
        project.save(output_dir / "MoveTaskUnderSameParent_out.mpp", SaveFileFormat.MPP)
        # ExEnd:MoveTaskUnderSameParent
    except OperationNotSupportedError as error:
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
