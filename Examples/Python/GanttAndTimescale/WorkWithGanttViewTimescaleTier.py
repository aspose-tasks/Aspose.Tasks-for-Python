"""Set three Gantt chart timescale tiers.

Source: Examples/CSharp/ExGanttChartView.cs, WorkWithTimescaleTier.
"""
from pathlib import Path
from datetime import datetime, timedelta
from aspose.tasks import Project, GanttChartView, TimeUnitType, Tsk
from aspose.tasks.visualization import TimescaleTier, TimescaleUnit, DateLabel, Timescale
from aspose.tasks.saving import PdfSaveOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    project = Project()
    view = GanttChartView()
    view.top_timescale_tier = TimescaleTier()
    view.middle_timescale_tier = TimescaleTier()
    view.bottom_timescale_tier = TimescaleTier()
    for tier, count, unit, label in (
        (view.top_timescale_tier, 2, TimescaleUnit.QUARTERS, DateLabel.QUARTER_Q_QYY),
        (view.middle_timescale_tier, 2, TimescaleUnit.WEEKS, DateLabel.WEEK_DDD_DD),
        (view.bottom_timescale_tier, 2, TimescaleUnit.DAYS, DateLabel.DAY_DDD),
    ):
        tier.count = count
        tier.unit = unit
        tier.label = label
        tier.show_ticks = False
    project.views.append(view)
    task1 = project.root_task.children.add("Task 1")
    task2 = project.root_task.children.add("Task 2")
    task1[Tsk.DURATION] = project.get_duration(24, TimeUnitType.HOUR)
    task2[Tsk.DURATION] = project.get_duration(40, TimeUnitType.HOUR)
    options = PdfSaveOptions()
    options.timescale = Timescale.DEFINED_IN_VIEW
    options.start_date = datetime.now() - timedelta(days=30)
    options.end_date = datetime.now() + timedelta(days=30)
    project.save(output_dir / "WorkWithTimescaleTier_out.pdf", options)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
