"""Specify custom TrueType font folders.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, UseCustomFontFolders.
"""
from pathlib import Path
import sys
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PresentationFormat

# Allow this example to run independently of run_examples.py.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from system_fonts import get_font_folders


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:UseCustomFontFolders
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = PdfSaveOptions()
    options.presentation_format = PresentationFormat.GANTT_CHART
    # Use installed system fonts unless a custom directory is supplied.
    options.font_settings.set_font_folders(get_font_folders(), True)
    project.save(output_dir / "EstimatedMilestoneTasks_out4.pdf", options)
    # ExEnd:UseCustomFontFolders


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
