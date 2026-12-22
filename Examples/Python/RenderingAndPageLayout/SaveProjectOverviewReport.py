"""Save the project overview report to a file.

Source: Examples/CSharp/ExProject.cs, SaveProjectOverviewReport.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:SaveProjectOverviewReport
    project = Project(data_dir / "Cyclic structure.mpp")
    project.save_report(output_dir / "SaveProjectOverviewReport_out.pdf")
    # ExEnd:SaveProjectOverviewReport


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
