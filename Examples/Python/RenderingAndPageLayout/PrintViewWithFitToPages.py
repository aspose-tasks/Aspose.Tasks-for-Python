"""Render a view with page scaling settings.

Source: Examples/CSharp/ExPageSettings.cs, PrintViewWithFitToPages.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project, ViewScreen
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import Timescale


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:PrintViewWithFitToPages
    project = Project(data_dir / "TaskUsageView.mpp")
    view = next(view for view in project.views if view.screen == ViewScreen.TASK_USAGE)
    settings = view.page_info.page_settings
    settings.adjust_to_percent_of_normal_size = False
    settings.pages_in_height = 2
    settings.pages_in_width = 1
    options = PdfSaveOptions()
    options.view_settings = view
    options.timescale = Timescale.DEFINED_IN_VIEW
    options.start_date = datetime(2000, 4, 1)
    options.end_date = datetime(2000, 12, 31)
    project.save(output_dir / "PrintViewWithFitToPages_out.pdf", options)
    # ExEnd:PrintViewWithFitToPages


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
