"""Set the hour label display format.

Source: Examples/CSharp/ExLabelDisplay.cs, WorkWithHourLabelDisplay.
"""
from pathlib import Path
from aspose.tasks import HourLabelDisplay, Project


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    project.display_options.hour_label = HourLabelDisplay.H
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
