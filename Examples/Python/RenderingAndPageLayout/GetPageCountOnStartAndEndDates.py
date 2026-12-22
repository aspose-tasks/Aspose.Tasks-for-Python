"""Count pages for a specified date range.

Source: Examples/CSharp/ExProject.cs, GetPageCountOnStartAndEndDates.
"""
from pathlib import Path
from datetime import timedelta
from aspose.tasks import Prj, Project
from aspose.tasks.visualization import PageSize, Timescale


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "GetNumberOfPages.mpp")
    print(project.get_page_count(PageSize.A3, Timescale.MONTHS,
                                 project[Prj.START_DATE] - timedelta(days=10),
                                 project[Prj.FINISH_DATE] + timedelta(days=30)))
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
