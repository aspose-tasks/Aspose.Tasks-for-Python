"""Render a task usage view on one page.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, WorkWithRenderToSinglePage.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PresentationFormat, Timescale


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithRenderToSinglePage
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = PdfSaveOptions()
    options.presentation_format = PresentationFormat.TASK_USAGE
    options.timescale = Timescale.DEFINED_IN_VIEW
    options.render_to_single_page = True
    options.start_date = datetime(2012, 12, 22)
    options.end_date = datetime(2013, 5, 10)
    project.save(output_dir / "WorkWithRenderToSinglePage_out.pdf", options)
    # ExEnd:WorkWithRenderToSinglePage


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
