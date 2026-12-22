"""Set resource email and Windows account metadata.

Source: Examples/CSharp/ExRsc.cs, SetResourceMetaProperties.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc
from aspose.tasks import OperationNotSupportedError


def run(output_dir: Path):
    # ExStart
    try:
        data_dir = Path(__file__).resolve().parents[2] / "Data"
        project = Project(data_dir / "Project.mpp")
        resource = project.resources.add("Rsc 1")
        resource[Rsc.E_MAIL_ADDRESS] = "1@gmail.com"
        resource[Rsc.WINDOWS_USER_ACCOUNT] = "user_acc1"
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
