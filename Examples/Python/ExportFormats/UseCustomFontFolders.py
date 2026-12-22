"""Specify custom TrueType font folders.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, UseCustomFontFolders.
"""
import os
import platform
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PresentationFormat


def get_font_folders():
    override = os.environ.get("ASPOSE_TASKS_FONT_DIR")
    if override:
        return [override]

    system = platform.system()
    if system == "Windows":
        folders = [
            Path(os.environ.get("SystemRoot", r"C:\Windows")) / "Fonts"
        ]
    elif system == "Darwin":
        folders = [
            Path("/System/Library/Fonts"),
            Path("/Library/Fonts"),
            Path.home() / "Library/Fonts",
        ]
    else:
        folders = [
            Path("/usr/share/fonts"),
            Path("/usr/local/share/fonts"),
            Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local/share") / "fonts",
            Path.home() / ".fonts",
        ]

    return [str(folder) for folder in folders if folder.is_dir()]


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
