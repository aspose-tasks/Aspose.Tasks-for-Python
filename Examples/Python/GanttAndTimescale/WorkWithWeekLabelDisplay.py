"""Set the week label display format.

Source: Examples/CSharp/ExLabelDisplay.cs, WorkWithWeekLabelDisplay.
"""
from pathlib import Path
from aspose.tasks import WeekLabelDisplay, Project


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    project.display_options.week_label = WeekLabelDisplay.W
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
