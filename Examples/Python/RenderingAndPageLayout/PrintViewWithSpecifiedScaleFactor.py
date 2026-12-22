"""Render a view with page scaling settings.

Source: Examples/CSharp/ExPageSettings.cs, PrintViewWithSpecifiedScaleFactor.
"""
from pathlib import Path
from aspose.tasks import Project, ViewScreen
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import Timescale


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:PrintViewWithSpecifiedScaleFactor
    project = Project(data_dir / "Input.mpp")
    view = next(view for view in project.views if view.screen == ViewScreen.GANTT)
    settings = view.page_info.page_settings
    settings.adjust_to_percent_of_normal_size = True
    settings.percent_of_normal_size = 33
    options = PdfSaveOptions()
    options.view_settings = view
    options.timescale = Timescale.DEFINED_IN_VIEW
    project.save(output_dir / "PrintViewWithSpecifiedScaleFactor_out.pdf", options)
    # ExEnd:PrintViewWithSpecifiedScaleFactor


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
