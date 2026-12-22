"""Use LZW compression for TIFF.

Source: Examples/CSharp/SavingOptions/ExImageSaveOptions.cs, SaveProjectAsTiff.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import ImageSaveOptions, SaveFileFormat
from aspose.tasks.saving import TiffCompression


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:SaveProjectAsTiff
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = ImageSaveOptions(SaveFileFormat.TIFF)
    options.tiff_compression = TiffCompression.LZW
    project.save(output_dir / "SaveProjectAsTiff_out.tif", options)
    # ExEnd:SaveProjectAsTiff


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
