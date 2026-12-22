"""List Primavera database projects and load the first one.

Source: Examples/CSharp/ExPrimaveraDbRead.cs, GetProjectInfosFromPrimaveraDb.
"""
import os
from pathlib import Path
from aspose.tasks import Project, Prj, TasksReadingException, OperationNotSupportedError
from aspose.tasks.connectivity import PrimaveraDbSettings
from aspose.tasks import PrimaveraDbReader


def run(output_dir: Path):
    # ExStart:GetProjectInfosFromPrimaveraDb
    connection_string = os.environ.get("ASPOSE_TASKS_PRIMAVERA_CONNECTION_STRING")
    if not connection_string:
        print("Manual example: a Primavera database connection string is required.")
        return
    try:
        settings = PrimaveraDbSettings(connection_string, 0)
        reader = PrimaveraDbReader(settings)
        infos = list(reader.get_project_infos())
        for info in infos:
            print(f"{info.uid} - '{info.short_name}' - '{info.name}'")
        project = reader.load_project(infos[0].uid)
        print(project[Prj.UID])
        print(project[Prj.NAME])
        print(project.primavera_properties.short_name)
    except OperationNotSupportedError as error:
        print(f"{error}\nPlease configure the database connection and provider.")
    except TasksReadingException as error:
        print(error)
    # ExEnd:GetProjectInfosFromPrimaveraDb


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
