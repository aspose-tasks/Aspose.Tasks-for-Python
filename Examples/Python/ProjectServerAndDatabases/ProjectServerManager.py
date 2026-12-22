"""Create a project with an explicit save timeout.

Source: Examples/CSharp/ExProjectServerManager.cs, ProjectServerManager.
"""
from pathlib import Path
import os
from aspose.tasks import ProjectServerCredentials, ProjectServerManager, ProjectOnlineException
from datetime import timedelta
from aspose.tasks import Project, ProjectServerSaveOptions


def run(output_dir: Path):
    # ExStart:ProjectServerManager
    # This example requires explicit Project Online credentials.
    url = os.environ.get("ASPOSE_TASKS_PROJECT_ONLINE_URL")
    user = os.environ.get("ASPOSE_TASKS_PROJECT_ONLINE_USER")
    password = os.environ.get("ASPOSE_TASKS_PROJECT_ONLINE_PASSWORD")
    if not all((url, user, password)):
        print("This example requires a configured Project Online account.")
        return
    credentials = ProjectServerCredentials(url, user, password)
    try:
        data_dir = Path(__file__).resolve().parents[2] / "Data"
        project = Project(data_dir / "Project1.mpp")
        manager = ProjectServerManager(credentials)
        options = ProjectServerSaveOptions()
        options.timeout = timedelta(seconds=10)
        manager.create_new_project(project, options)
    except ProjectOnlineException as error:
        print(error)
    # ExEnd:ProjectServerManager


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
