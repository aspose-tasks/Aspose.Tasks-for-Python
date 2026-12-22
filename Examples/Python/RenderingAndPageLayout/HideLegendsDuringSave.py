"""Set legend drawing options.

Source: Examples/CSharp/SavingOptions/ExSaveOptions.cs, HideLegendsDuringSave.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions, LegendDrawingOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:HideLegendsDuringSave
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "CreateProject2.mpp")
    options = PdfSaveOptions()
    options.legend_drawing_options = LegendDrawingOptions.NO_LEGEND
    project.save(output_dir / "HideLegendsDuringSave_out.pdf", options)
    # ExEnd:HideLegendsDuringSave


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
