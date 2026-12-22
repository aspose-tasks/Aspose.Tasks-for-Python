"""Compare explicit page sizes, portrait orientation, and custom paper settings.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, WorkWithIsPortrait.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, ViewScreen
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import Timescale, PageSize
from aspose.tasks.types import SizeF


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithIsPortrait
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    view = next(view for view in project.views if view.screen == ViewScreen.GANTT)
    options = PdfSaveOptions()
    options.timescale = Timescale.DEFINED_IN_VIEW
    options.start_date = datetime(2012, 12, 22)
    options.end_date = datetime(2013, 5, 10)
    options.view_settings = view
    # The source view has an unsupported paper size ID (0).
    # Use an explicit size instead of DEFINED_IN_VIEW.
    options.page_size = PageSize.LETTER
    project.save(output_dir / "WorkWithIsPortrait_out1.pdf", options)
    options.page_size = PageSize.A4
    options.is_portrait = True
    project.save(output_dir / "WorkWithIsPortrait_out2.pdf", options)
    options.custom_page_size = SizeF(400, 600)
    project.save(output_dir / "WorkWithIsPortrait_out3.pdf", options)
    # ExEnd:WorkWithIsPortrait


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
