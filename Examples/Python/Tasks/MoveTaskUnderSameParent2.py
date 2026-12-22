"""Move a task before a sibling selected by name.

Source: Examples/CSharp/ExTask.cs, MoveTaskUnderSameParent2.
"""
from pathlib import Path
from aspose.tasks import OperationNotSupportedError, Project, Tsk
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:MoveTaskUnderSameParent2
        project = Project(data_dir / "MoveTask.mpp")
        task = project.root_task.children.get_by_id(5)
        target_task = next(t for t in project.root_task.children if t[Tsk.NAME] == "Task4")
        task.move_to_sibling(target_task)
        # Alternatively, move the task to the end of the collection:
        # task.move_to_sibling(None)
        project.save(output_dir / "MoveTaskUnderSameParent_out.mpp", SaveFileFormat.MPP)
        # ExEnd:MoveTaskUnderSameParent2
    except OperationNotSupportedError as error:
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
