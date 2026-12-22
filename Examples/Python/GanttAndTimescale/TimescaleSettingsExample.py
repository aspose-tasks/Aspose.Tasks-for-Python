"""Render images at three timescales.

Source: Examples/CSharp/SavingOptions/ExSaveOptions.cs, TimescaleSettingsExample.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import ImageSaveOptions, SaveFileFormat
from aspose.tasks.visualization import Timescale


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:TimescaleSettingsExample
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Project2.mpp")
    project.save(output_dir / "NewProductDevDays_out.jpeg", ImageSaveOptions(SaveFileFormat.JPEG))
    options = ImageSaveOptions(SaveFileFormat.JPEG)
    options.timescale = Timescale.THIRDS_OF_MONTHS
    project.save(output_dir / "NewProductDevThirdsOfMonths_out.jpeg", options)
    options.timescale = Timescale.MONTHS
    project.save(output_dir / "NewProductDevMonths_out.jpeg", options)
    # ExEnd:TimescaleSettingsExample


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
