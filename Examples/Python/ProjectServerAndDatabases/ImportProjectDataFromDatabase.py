"""Import a project from a Microsoft Project Server database.

Source: Examples/CSharp/ExMspDbSettings.cs, ImportProjectDataFromDatabase.
"""
import os
from pathlib import Path
from uuid import UUID
from aspose.tasks import Project
from aspose.tasks.connectivity import MspDbSettings
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    # ExStart:ImportProjectDataFromDatabase
    connection_string = os.environ.get("ASPOSE_TASKS_MSP_DB_CONNECTION_STRING")
    if not connection_string:
        print("Manual example: a Project Server database connection string is required.")
        return
    output_dir.mkdir(parents=True, exist_ok=True)
    settings = MspDbSettings(connection_string, UUID("E6426C44-D6CB-4B9C-AF16-48910ACE0F54"))
    settings.schema = "dbo"
    print(f"Project GUID to load: {settings.project_guid}")
    project = Project(settings)
    project.save(output_dir / "ImportProjectDataFromDatabase_out.mpp", SaveFileFormat.MPP)
    # ExEnd:ImportProjectDataFromDatabase


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
