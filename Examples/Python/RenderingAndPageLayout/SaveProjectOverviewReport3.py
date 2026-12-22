"""Save a burndown report to a stream.

Source: Examples/CSharp/ExProject.cs, SaveProjectOverviewReport3.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.visualization import ReportType


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:SaveProjectOverviewReport3
    project = Project(data_dir / "Cyclic structure.mpp")
    with (output_dir / "SaveProjectOverviewReport_out.pdf").open("wb") as stream:
        project.save_report(stream, ReportType.BURNDOWN)
    # ExEnd:SaveProjectOverviewReport3


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
