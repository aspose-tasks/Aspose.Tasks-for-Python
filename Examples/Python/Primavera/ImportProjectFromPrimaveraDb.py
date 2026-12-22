"""Import a Primavera project using the Microsoft.Data.Sqlite provider.

Source: Examples/CSharp/ExPrimaveraDbRead.cs, ImportProjectFromPrimaveraDb.
"""
import os
from pathlib import Path
from aspose.tasks import Project, Prj, TasksReadingException, OperationNotSupportedError
from aspose.tasks.connectivity import PrimaveraDbSettings


def run(output_dir: Path):
    # The source selects SqliteFactory.Instance; supply a SQLite-compatible
    # connection string rather than the SQL Server connection string in the
    # original helper.
    connection_string = os.environ.get("ASPOSE_TASKS_PRIMAVERA_SQLITE_CONNECTION_STRING")
    if not connection_string:
        print("Manual example: a Primavera SQLite connection string is required.")
        return

    # ExStart:ImportProjectFromPrimaveraDB
    try:
        settings = PrimaveraDbSettings(connection_string, 4502)
        settings.provider_invariant_name = "Microsoft.Data.Sqlite"
        print(f"Project UID to read: {settings.project_id}")

        project = Project(settings)
        print(project[Prj.UID])
        print(project[Prj.NAME])
        print(project.primavera_properties.short_name)
    except OperationNotSupportedError as error:
        print(f"{error}\nPlease configure the database connection and provider.")
    except TasksReadingException as error:
        print(error)
    # ExEnd:ImportProjectFromPrimaveraDB


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
