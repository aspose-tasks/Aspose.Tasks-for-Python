"""Read projects and their resource counts.

Source: Examples/CSharp/ExProjectServerManager.cs, ReadingProjectOnline.
"""
from pathlib import Path
import os
from aspose.tasks import ProjectServerCredentials, ProjectServerManager, ProjectOnlineException


def run(output_dir: Path):
    # ExStart:ReadingProjectOnline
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
        for info in manager.get_project_list():
            project = manager.get_project(info.id)
            print(f"{info.name} - {info.created_date} - {info.last_saved_date}")
            print(f"Resources count: {len(project.resources)}")
    except ProjectOnlineException as error:
        print(error)
    # ExEnd:ReadingProjectOnline


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
