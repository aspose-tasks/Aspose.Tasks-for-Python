"""Read metadata for projects in Project Online.

Source: Examples/CSharp/ExProjectInfo.cs, WorkWithProjectInfo.
"""
from pathlib import Path
import os
from aspose.tasks import ProjectServerCredentials, ProjectServerManager, ProjectOnlineException


def run(output_dir: Path):
    # ExStart:WorkWithProjectInfo
    # This example requires explicit Project Online credentials.
    url = os.environ.get("ASPOSE_TASKS_PROJECT_ONLINE_URL")
    user = os.environ.get("ASPOSE_TASKS_PROJECT_ONLINE_USER")
    password = os.environ.get("ASPOSE_TASKS_PROJECT_ONLINE_PASSWORD")
    if not all((url, user, password)):
        print("This example requires a configured Project Online account.")
        return
    credentials = ProjectServerCredentials(url, user, password)
    manager = ProjectServerManager(credentials)
    print("Print information about projects:")
    for info in manager.get_project_list():
        print(f"Id: {info.id}")
        print(f"Name: {info.name}")
        print(f"Description: {info.description}")
        print(f"Created Date: {info.created_date}")
        print(f"Last Saved Date: {info.last_saved_date}")
        print(f"Last Published Date: {info.last_published_date}")
        print(f"Is Checked Out: {info.is_checked_out}")
    # ExEnd:WorkWithProjectInfo


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
