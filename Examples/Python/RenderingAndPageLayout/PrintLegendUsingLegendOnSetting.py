"""Use legend options stored in a project view.

Source: Examples/CSharp/SavingOptions/ExSaveOptions.cs, PrintLegendUsingLegendOnSetting.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions, LegendDrawingOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:PrintLegendUsingLegendOnSetting
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "CreateProject2.mpp")
    view = project.views.get_by_name("&Gantt Chart")
    print(f"LegendOn option defined in view '{view.name}': {view.page_info.legend.legend_on}")
    options = PdfSaveOptions()
    options.legend_drawing_options = LegendDrawingOptions.DEFINED_IN_VIEW
    options.view_settings = view
    project.save(output_dir / "Legend_DefinedInView.pdf", options)
    # ExEnd:PrintLegendUsingLegendOnSetting


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
