"""Create a new project in Project Online.

Source: Examples/CSharp/ExProjectServerManager.cs, ProjectServerManagerCreateNewProject.
"""
from pathlib import Path
import os
from aspose.tasks import ProjectServerCredentials, ProjectServerManager, ProjectOnlineException
from aspose.tasks import Project


def run(output_dir: Path):
    # ExStart:ProjectServerManagerCreateNewProject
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
        manager.create_new_project(project)
    except ProjectOnlineException as error:
        print(error)
    # ExEnd:ProjectServerManagerCreateNewProject


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
