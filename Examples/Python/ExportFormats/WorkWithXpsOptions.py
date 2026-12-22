"""Render metafiles as bitmaps during XPS export.

Source: Examples/CSharp/SavingOptions/ExXpsOptions.cs, WorkWithXpsOptions.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import XpsOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithXpsOptions
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = XpsOptions()
    options.render_metafile_as_bitmap = True
    project.save(output_dir / "UseSvgOptions_out.xps", options)
    # ExEnd:WorkWithXpsOptions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
