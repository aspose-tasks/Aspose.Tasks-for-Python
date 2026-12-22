"""Save MPP to a stream while removing invalid assignments.

Source: Examples/CSharp/SavingOptions/ExMppSaveOptions.cs, CreateEmptyProjectToSaveToStreamOptions.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import MPPSaveOptions
from aspose.tasks import OperationNotSupportedError


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:CreateEmptyProjectToSaveToStreamOptions
    try:
        data_dir = Path(__file__).resolve().parents[2] / "Data"
        with (output_dir / "EmptyProjectSaveStream_out.xml").open("wb") as stream:
            project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
            options = MPPSaveOptions()
            options.remove_invalid_assignments = True
            project.save(stream, options)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd:CreateEmptyProjectToSaveToStreamOptions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
