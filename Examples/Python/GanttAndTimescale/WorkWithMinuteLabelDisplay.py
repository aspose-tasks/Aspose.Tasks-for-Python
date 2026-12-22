"""Set the minute label display format.

Source: Examples/CSharp/ExLabelDisplay.cs, WorkWithMinuteLabelDisplay.
"""
from pathlib import Path
from aspose.tasks import MinuteLabelDisplay, Project


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    project.display_options.minute_label = MinuteLabelDisplay.M
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
