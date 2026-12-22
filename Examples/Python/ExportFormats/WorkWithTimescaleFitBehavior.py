"""Scale the timeline to the end of the page.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, WorkWithTimescaleFitBehavior.
"""
from pathlib import Path
from aspose.tasks import Prj, Project
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PageSize, TimescaleFitBehavior


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithTimescaleFitBehavior
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = PdfSaveOptions()
    options.page_size = PageSize.A4
    options.start_date = project[Prj.START_DATE]
    options.end_date = project[Prj.FINISH_DATE]
    options.view_settings = project.default_view
    options.timescale_fit_behavior = TimescaleFitBehavior.SCALE_TO_END_OF_PAGE
    project.save(output_dir / "WorkWithPageSizeDefinedInView_out.pdf", options)
    # ExEnd:WorkWithTimescaleFitBehavior


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
