"""Read a Primavera database project using database settings.

Source: Examples/CSharp/ExProject.cs, ImportProjectFromPrimaveraDB.
"""
import os
from pathlib import Path
from aspose.tasks import Project, Prj, TasksReadingException, OperationNotSupportedError
from aspose.tasks.connectivity import PrimaveraDbSettings


def run(output_dir: Path):
    # ExStart:ImportProjectFromPrimaveraDB
    connection_string = os.environ.get("ASPOSE_TASKS_PRIMAVERA_CONNECTION_STRING")
    if not connection_string:
        print("Manual example: a Primavera database connection string is required.")
        return
    try:
        settings = PrimaveraDbSettings(connection_string, 4502)
        project = Project(settings)
        print(project[Prj.NAME])
    except OperationNotSupportedError as error:
        print(f"{error}\nPlease configure the database connection and provider.")
    except TasksReadingException as error:
        print(error)
    # ExEnd:ImportProjectFromPrimaveraDB


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
