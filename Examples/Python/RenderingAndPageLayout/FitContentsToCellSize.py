"""Fit task usage contents to cell sizes.

Source: Examples/CSharp/SavingOptions/ExSaveOptions.cs, FitContentsToCellSize.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PresentationFormat, Timescale


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:FitContentsToCellSize
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "CreateProject2.mpp")
    options = PdfSaveOptions()
    options.fit_content = True
    options.timescale = Timescale.MONTHS
    options.presentation_format = PresentationFormat.TASK_USAGE
    project.save(output_dir / "FitContentsToCellSize_out.pdf", options)
    # ExEnd:FitContentsToCellSize


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
