"""Import Primavera project data from a SQLite database.

Source: Examples/CSharp/ExDbSettings.cs, ImportProjectFromPrimaveraDBSQLite.
"""
import os
from pathlib import Path
from aspose.tasks import Project, Prj, TasksReadingException, OperationNotSupportedError
from aspose.tasks.connectivity import PrimaveraDbSettings
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    # ExStart:ImportProjectFromPrimaveraDBSQLite
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    database = Path(os.environ.get("ASPOSE_TASKS_PRIMAVERA_SQLITE_FILE", str(data_dir / "PPMDBSQLite.db")))
    if not database.is_file():
        print("Manual example: provide the Primavera SQLite database file.")
        return
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        settings = PrimaveraDbSettings(f"Data Source={database}", 4502)
        settings.provider_invariant_name = "System.Data.SQLite"
        print(f"Connection String: {settings.connection_string}")
        print(f"Provider Name: {settings.provider_invariant_name}")
        project = Project(settings)
        project.save(output_dir / "SupportForSQLiteDatabase_out.mpp", SaveFileFormat.MPP)
    except (ValueError, TasksReadingException) as error:
        print(f"{error}\nPlease configure the database connection and provider.")
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd:ImportProjectFromPrimaveraDBSQLite


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
