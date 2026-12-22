"""Create a task linked to a subproject.

Source: Examples/CSharp/ExTsk.cs, CreateSubProjectTask.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.saving import SaveFileFormat
from aspose.tasks import OperationNotSupportedError


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        data_dir = Path(__file__).resolve().parents[2] / "Data"
        project = Project(data_dir / "SubProjectTask.mpp")
        task = project.root_task.children.add("Task 1")
        task[Tsk.SUBPROJECT_NAME] = str(data_dir / "subProject.mpp")
        project.save(output_dir / "CreateSubProjectTask_out.mpp", SaveFileFormat.MPP)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
