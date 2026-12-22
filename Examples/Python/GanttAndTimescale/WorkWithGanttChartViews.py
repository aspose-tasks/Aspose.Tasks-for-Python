"""Set Gantt chart visual properties.

Source: Examples/CSharp/ExGanttChartView.cs, WorkWithGanttChartViews.
"""
from pathlib import Path
from aspose.tasks import GanttBarSize, Prj, Project
from aspose.tasks.types import Color
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Project2.mpp")
    project[Prj.STATUS_DATE] = project[Prj.START_DATE]
    view = list(project.views)[0]
    view.bar_rounding = False
    view.bar_size = GanttBarSize.BAR_SIZE24
    view.hide_rollup_bars_when_summary_expanded = True
    view.non_working_time_color = Color.azure
    view.roll_up_gantt_bars = True
    view.show_bar_splits = True
    view.show_drawings = True
    view.timescale_size_percentage = 10
    project.save(output_dir / "WorkWithGanttChartViews_out.pdf", SaveFileFormat.PDF)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
