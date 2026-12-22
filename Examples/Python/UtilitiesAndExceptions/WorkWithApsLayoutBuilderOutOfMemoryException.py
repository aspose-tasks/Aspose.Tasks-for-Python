"""Handle rendering failures for very detailed timescales.

Source: Examples/CSharp/ExApsLayoutBuilderOutOfMemoryException.cs, WorkWithApsLayoutBuilderOutOfMemoryException.
"""
from pathlib import Path
from aspose.tasks import Project, ApsLayoutBuilderOutOfMemoryException, BitmapInvalidSizeException
from aspose.tasks.saving import ImageSaveOptions, SaveFileFormat
from aspose.tasks.visualization import Timescale, TimescaleUnit


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    try:
        project = Project(data_dir / "Blank2010.mpp")
        view = list(project.views)[0]
        view.middle_timescale_tier.unit = TimescaleUnit.HOURS
        view.bottom_timescale_tier.unit = TimescaleUnit.MINUTES
        view.bottom_timescale_tier.count = 1
        options = ImageSaveOptions(SaveFileFormat.PNG)
        options.timescale = Timescale.DEFINED_IN_VIEW
        project.save(output_dir / "SaveToStreamWithOptionsAndCatchException_out.mpp", options)
    except (ApsLayoutBuilderOutOfMemoryException, BitmapInvalidSizeException) as error:
        print(error)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
