"""Render the timescale tiers defined in the Gantt view.

Source: Examples/CSharp/SavingOptions/ExSaveOptions.cs, WorkWithTimescaleTier.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import ImageSaveOptions, SaveFileFormat
from aspose.tasks.visualization import DateLabel, Timescale, TimescaleUnit


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithTimescaleTier
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "CreateProject2.mpp")
    view = list(project.views)[0]
    view.middle_timescale_tier.unit = TimescaleUnit.MONTHS
    view.middle_timescale_tier.count = 1
    view.middle_timescale_tier.label = DateLabel.MONTH_MMMM
    view.bottom_timescale_tier.unit = TimescaleUnit.DAYS
    view.bottom_timescale_tier.count = 1
    view.bottom_timescale_tier.label = DateLabel.DAY_DDD_DD
    options = ImageSaveOptions(SaveFileFormat.PNG)
    options.timescale = Timescale.DEFINED_IN_VIEW
    project.save(output_dir / "WorkWithTimescaleTier_out.png", options)
    # ExEnd:WorkWithTimescaleTier


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
