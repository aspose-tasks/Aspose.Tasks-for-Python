"""Inspect reading exception messages and log text.

Source: Examples/CSharp/ExTasksReadingException.cs, HandleProjectReadingException.
"""
from pathlib import Path
from aspose.tasks import Project, TasksReadingException, OperationNotSupportedError
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    try:
        project = Project(data_dir / "Project.mpp")
        project.save(output_dir / "HandleExceptions_out.mpp", SaveFileFormat.MPP)
    except TasksReadingException as error:
        print("Message:")
        print(error)
        print("Log:")
        print(error.log_text)
        if error.__cause__ is not None:
            print("Inner exception message:")
            print(error.__cause__)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
