"""Create a project using a pre-obtained SharePoint authentication token.

Source: Examples/CSharp/ExProjectServerCredentials.cs, CreateProjectInProjectServer2.
"""
import os
from pathlib import Path
from aspose.tasks import Project, ProjectOnlineException, ProjectServerCredentials, ProjectServerManager, OperationNotSupportedError


def run(output_dir: Path):
    # ExStart:CreateProjectInProjectServer2
    url = os.environ.get("ASPOSE_TASKS_PROJECT_ONLINE_URL")
    token = os.environ.get("ASPOSE_TASKS_PROJECT_ONLINE_AUTH_TOKEN")
    if not url or not token:
        print("Manual example: provide a Project Online URL and authentication token.")
        return
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    try:
        project = Project(data_dir / "Project1.mpp")
        credentials = ProjectServerCredentials(url, token)
        # Do not log the authentication token.
        print(f"Project Server Auth Token configured: {bool(credentials.auth_token)}")
        print(f"Project Server Site Url: {credentials.site_url}")
        print(f"Project Server User Name: {credentials.user_name}")
        manager = ProjectServerManager(credentials)
        manager.create_new_project(project)
    except ProjectOnlineException as error:
        print(error)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd:CreateProjectInProjectServer2


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
