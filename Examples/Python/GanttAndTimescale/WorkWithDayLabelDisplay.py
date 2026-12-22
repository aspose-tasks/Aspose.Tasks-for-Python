"""Set the day label display format.

Source: Examples/CSharp/ExLabelDisplay.cs, WorkWithDayLabelDisplay.
"""
from pathlib import Path
from aspose.tasks import DayLabelDisplay, Project


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    project.display_options.day_label = DayLabelDisplay.D
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
