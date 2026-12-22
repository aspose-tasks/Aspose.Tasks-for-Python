"""Create a summary task and subtask.

Source: Examples/CSharp/ExTask.cs, CreateTasks.
"""
from pathlib import Path
from aspose.tasks import OperationNotSupportedError, Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:CreateTasks
        project = Project()
        task = project.root_task.children.add("Summary1")
        task.children.add("Subtask1")
        project.save(output_dir / "CreateTasks_out.xml", SaveFileFormat.XML)
        # ExEnd:CreateTasks
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
