"""Export raw project data for troubleshooting.

Source: Examples/CSharp/ExProjectServerManager.cs, ReadingRawProjectData.
"""
from pathlib import Path
import os
from aspose.tasks import ProjectServerCredentials, ProjectServerManager, ProjectOnlineException
import shutil


def run(output_dir: Path):
    # ExStart:ReadingRawProjectData
    # This example requires explicit Project Online credentials.
    url = os.environ.get("ASPOSE_TASKS_PROJECT_ONLINE_URL")
    user = os.environ.get("ASPOSE_TASKS_PROJECT_ONLINE_USER")
    password = os.environ.get("ASPOSE_TASKS_PROJECT_ONLINE_PASSWORD")
    if not all((url, user, password)):
        print("This example requires a configured Project Online account.")
        return
    credentials = ProjectServerCredentials(url, user, password)
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        manager = ProjectServerManager(credentials)
        for info in manager.get_project_list():
            project = manager.get_project(info.id)
            print(f"{info.name} - {info.created_date} - {info.last_saved_date}")
            print(f"Resources count: {len(project.resources)}")
            with manager.get_project_raw_data(info.id) as source, (output_dir / "projectRawData.zip").open("wb") as target:
                shutil.copyfileobj(source, target)
    except ProjectOnlineException as error:
        print(error)
    # ExEnd:ReadingRawProjectData


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
