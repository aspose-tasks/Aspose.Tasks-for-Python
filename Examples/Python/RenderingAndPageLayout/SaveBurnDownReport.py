"""Save a burndown report to a binary stream.

Source: Examples/CSharp/ExReportType.cs, SaveBurnDownReport.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError
from aspose.tasks.visualization import ReportType


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        project = Project(data_dir / "Homemoveplan.mpp")
        with (output_dir / "Burndown_out.pdf").open("wb") as stream:
            project.save_report(stream, ReportType.BURNDOWN)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
