"""Save a cost overview report.

Source: Examples/CSharp/ExProject.cs, SaveCostOverviewReport.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.visualization import ReportType


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "OzBuild 16 Orig.mpp")
    project.save_report(output_dir / "CostOverview_out.pdf", ReportType.COST_OVERVIEW)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
