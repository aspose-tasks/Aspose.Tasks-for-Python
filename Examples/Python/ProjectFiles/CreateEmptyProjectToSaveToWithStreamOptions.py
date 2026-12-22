"""Save an MPP project to a binary stream.

Source: Examples/CSharp/ExProject.cs, CreateEmptyProjectToSaveToWithStreamOptions.
"""
from pathlib import Path
from aspose.tasks import OperationNotSupportedError, Project
from aspose.tasks.saving import MPPSaveOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:CreateEmptyProjectToSaveToStreamWithMPPSaveOptions
        with (output_dir / "EmptyProjectSaveStream_out.mpp").open("wb") as stream:
            project = Project()
            project.save(stream, MPPSaveOptions())
        # ExEnd:CreateEmptyProjectToSaveToStreamWithMPPSaveOptions
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
