"""Inspect the Gantt view's paper settings and export with an explicit page size.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, WorkWithPageSizeDefinedInView.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, ViewScreen
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PageSize, Timescale, PresentationFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithPageSizeDefinedInView
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    view = next(view for view in project.views if view.screen == ViewScreen.GANTT)
    print(f"Page size specified in view settings: {view.page_info.page_settings.paper_size}")
    print(f"Page orientation: {'Portrait' if view.page_info.page_settings.is_portrait else 'Landscape'}")
    options = PdfSaveOptions()
    # The source view has an unsupported paper size ID (0).
    # Use an explicit size instead of DEFINED_IN_VIEW.
    options.page_size = PageSize.A4
    options.timescale = Timescale.DEFINED_IN_VIEW
    options.start_date = datetime(2012, 12, 22)
    options.end_date = datetime(2013, 5, 10)
    options.presentation_format = PresentationFormat.GANTT_CHART
    project.save(output_dir / "WorkWithPageSizeDefinedInView_out.pdf", options)
    # ExEnd:WorkWithPageSizeDefinedInView


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
