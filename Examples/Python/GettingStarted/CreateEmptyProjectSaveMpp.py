"""Save an empty project using the internal MPP template.

Source: Examples/CSharp/ExProject.cs, CreateEmptyProjectSaveMpp.
"""
from pathlib import Path
from aspose.tasks import OperationNotSupportedError, Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:CreateEmptyProjectSaveMPP
        project = Project()
        project.save(output_dir / "CreateEmptyProjectSaveMPP_out.mpp", SaveFileFormat.MPP)
        # ExEnd:CreateEmptyProjectSaveMPP
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
