"""Inspect operation and log text for writing errors.

Source: Examples/CSharp/ExTasksLoggedException.cs, PrintTaskWritingException.
"""
from pathlib import Path
from aspose.tasks import Project, TasksWritingException, OperationNotSupportedError
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    try:
        project = Project(data_dir / "PrintTaskWritingException.mpp")
        project.save(output_dir / "PrintTaskWritingException_out.MPP", SaveFileFormat.MPP)
    except TasksWritingException as error:
        print(f"Exception Operation: {error.operation}")
        print("Exception Log Text:")
        print(error.log_text)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
