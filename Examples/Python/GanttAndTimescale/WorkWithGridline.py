"""Render dashed Gantt row gridlines.

Source: Examples/CSharp/ExGridline.cs, WorkWithGridline.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import ImageSaveOptions, SaveFileFormat
from aspose.tasks.visualization import Gridline, GridlineType, LinePattern


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithGridline
    project = Project(data_dir / "CreateProject2.mpp")
    options = ImageSaveOptions(SaveFileFormat.PNG)
    gridline = Gridline()
    gridline.gridline_type = GridlineType.GANTT_ROW
    gridline.pattern = LinePattern.DASHED
    options.gridlines = [gridline]
    project.save(output_dir / "PrintProjectPagesToSeparateFiles_out.png", options)
    # ExEnd:WorkWithGridline


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
