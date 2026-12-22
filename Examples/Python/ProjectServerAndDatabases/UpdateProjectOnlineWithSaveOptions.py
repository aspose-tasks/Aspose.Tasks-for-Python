"""Update a project using a custom save timeout.

Source: Examples/CSharp/SavingOptions/ExProjectServerSaveOptions.cs, UpdateProjectInProjectOnlineWithOptions.
"""
from pathlib import Path
import os
from aspose.tasks import ProjectServerCredentials, ProjectServerManager, ProjectOnlineException
from datetime import datetime, timedelta
from aspose.tasks import Prj, Tsk, TimeUnitType, ProjectServerSaveOptions, OperationNotSupportedError


def run(output_dir: Path):
    # ExStart:UpdateProjectInProjectOnlineWithOptions
    # This example requires explicit Project Online credentials.
    url = os.environ.get("ASPOSE_TASKS_PROJECT_ONLINE_URL")
    user = os.environ.get("ASPOSE_TASKS_PROJECT_ONLINE_USER")
    password = os.environ.get("ASPOSE_TASKS_PROJECT_ONLINE_PASSWORD")
    if not all((url, user, password)):
        print("This example requires a configured Project Online account.")
        return
    credentials = ProjectServerCredentials(url, user, password)
    try:
        manager = ProjectServerManager(credentials)
        info = next((info for info in manager.get_project_list() if info.name == "My project"), None)
        if info is None:
            print("Project 'My project' not found in working store of Project Online account.")
            return
        project = manager.get_project(info.id)
        project[Prj.FINISH_DATE] = datetime(2020, 3, 1)
        task = project.root_task.children.add("New task")
        task[Tsk.START] = datetime(2020, 2, 26)
        task[Tsk.DURATION] = project.get_duration(2, TimeUnitType.DAY)
        options = ProjectServerSaveOptions()
        options.timeout = timedelta(minutes=5)
        manager.update_project(project, options)
    except ProjectOnlineException as error:
        print(f"Failed to update the project. Error: {error}")
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd:UpdateProjectInProjectOnlineWithOptions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
