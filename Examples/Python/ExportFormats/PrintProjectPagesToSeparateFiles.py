"""Render separate PNG files with customized gridlines.

Source: Examples/CSharp/SavingOptions/ExImageSaveOptions.cs, PrintProjectPagesToSeparateFiles.
"""
from pathlib import Path
from datetime import timedelta
from aspose.tasks import Prj, Project
from aspose.tasks.saving import ImageSaveOptions, SaveFileFormat, LegendDrawingOptions
from aspose.tasks.visualization import PageSize, Gridline, GridlineType, LinePattern
from aspose.tasks.types import Color


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:PrintProjectPagesToSeparateFiles
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Homemoveplan.mpp")
    options = ImageSaveOptions(SaveFileFormat.PNG)
    options.start_date = project[Prj.START_DATE] - timedelta(days=3)
    options.end_date = project[Prj.FINISH_DATE]
    options.mark_critical_tasks = True
    options.legend_drawing_options = LegendDrawingOptions.NO_LEGEND
    options.font_settings.default_font_name = "Segoe UI Black"
    options.font_settings.use_project_default_font = False
    options.page_size = PageSize.LETTER
    gridline = Gridline()
    gridline.gridline_type = GridlineType.GANTT_ROW
    gridline.color = Color.cornflower_blue
    gridline.pattern = LinePattern.DASHED
    options.gridlines = [gridline]
    project.save(output_dir / "PrintProjectPagesToSeparateFiles1_out.png", options)
    options.render_to_single_page = False
    project.save(output_dir / "PrintProjectPagesToSeparateFiles2_out.png", options)
    # ExEnd:PrintProjectPagesToSeparateFiles


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
