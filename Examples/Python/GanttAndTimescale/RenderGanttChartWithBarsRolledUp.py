"""Render rolled-up Gantt bars.

Source: Examples/CSharp/SavingOptions/ExSaveOptions.cs, RenderGanttChartWithBarsRolledUp.
"""
from pathlib import Path
from aspose.tasks import Prj, Project
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PageSize, PresentationFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:RenderGanttChartWithBarsRolledUp
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Project2.mpp")
    project.display_options.show_project_summary_task = True
    project[Prj.SHOW_PROJECT_SUMMARY_TASK] = True
    options = PdfSaveOptions()
    options.presentation_format = PresentationFormat.GANTT_CHART
    options.fit_content = True
    options.roll_up_gantt_bars = True
    options.page_size = PageSize.A3
    project.save(output_dir / "RenderGanttChartWithBarsRolledUp_out.pdf", options)
    # ExEnd:RenderGanttChartWithBarsRolledUp


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
