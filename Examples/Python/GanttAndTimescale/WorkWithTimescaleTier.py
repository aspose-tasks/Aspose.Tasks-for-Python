"""Customize timescale labels using a Python callback.

Source: Examples/CSharp/ExTimescaleTier.cs, WorkWithTimescaleTier.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project, Prj
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import TimescaleTier, TimescaleUnit, DateLabel, HorizontalStringAlignment, Timescale


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:CustomizeTimescaleTierLabels
    project = Project(data_dir / "CreateProject1.mpp")
    project.task_links.add(project.root_task.children.add("Task 1"), project.root_task.children.add("Task 2"))
    view = project.default_view
    tier = TimescaleTier()
    tier.unit = TimescaleUnit.WEEKS
    tier.count = 1
    tier.label = DateLabel.WEEK_DDD_DD
    tier.alignment = HorizontalStringAlignment.CENTER
    tier.show_ticks = True
    tier.uses_fiscal_year = True
    view.middle_timescale_tier = tier
    view.top_timescale_tier = TimescaleTier(TimescaleUnit.MONTHS, 1)
    months = ("Янв.", "Фев.", "Мар.", "Апр.", "Май", "Июнь", "Июль", "Авг.", "Сен.", "Окт.", "Ноя.", "Дек.")
    view.top_timescale_tier.date_time_converter = lambda date: months[date.month - 1]
    project[Prj.TIMESCALE_START] = datetime(2012, 7, 30)
    project[Prj.TIMESCALE_FINISH] = datetime(2012, 10, 6)
    options = PdfSaveOptions()
    options.timescale = Timescale.DEFINED_IN_VIEW
    project.save(output_dir / "CustomizeTimescaleTierLabels_out.pdf", options)
    # ExEnd:CustomizeTimescaleTierLabels


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
