"""Reduce whitespace above the PDF footer.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, ReducingGapBetweenTasksListAndFooter.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PageSize, Timescale


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:ReducingGapBetweenTasksListAndFooter
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = PdfSaveOptions()
    options.reduce_footer_gap = True
    options.page_size = PageSize.A0
    options.timescale = Timescale.DAYS
    project.save(output_dir / "ReducingGapBetweenTasksListAndFooter_out.pdf", options)
    # ExEnd:ReducingGapBetweenTasksListAndFooter


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
