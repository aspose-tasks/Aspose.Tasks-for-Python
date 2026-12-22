"""Reduce whitespace above the HTML footer.

Source: Examples/CSharp/SavingOptions/ExHtmlSaveOptions.cs, ReducingGapBetweenTasksListAndFooter.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import HtmlSaveOptions
from aspose.tasks.visualization import PageSize, Timescale


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:ReducingGapBetweenTasksListAndFooter
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = HtmlSaveOptions()
    options.reduce_footer_gap = True
    options.include_project_name_in_page_header = False
    options.include_project_name_in_title = False
    options.page_size = PageSize.A0
    options.timescale = Timescale.DAYS
    project.save(output_dir / "ReducingGapBetweenTasksListAndFooter_out.html", options)
    # ExEnd:ReducingGapBetweenTasksListAndFooter


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
