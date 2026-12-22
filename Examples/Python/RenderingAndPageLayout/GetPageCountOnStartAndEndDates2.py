"""Count pages using paper size and timescale.

Source: Examples/CSharp/ExProject.cs, GetPageCountOnStartAndEndDates2.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.visualization import PageSize, Timescale


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "GetNumberOfPages.mpp")
    print(project.get_page_count(PageSize.A3, Timescale.MONTHS))
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
