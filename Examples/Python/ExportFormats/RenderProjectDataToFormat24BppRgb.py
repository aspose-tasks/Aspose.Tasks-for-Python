"""Render a TIFF with 24-bit RGB and specified resolution.

Source: Examples/CSharp/SavingOptions/ExImageSaveOptions.cs, RenderProjectDataToFormat24BppRgb.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import ImageSaveOptions, SaveFileFormat
from aspose.tasks.types import PixelFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:RenderProjectDataToFormat24BppRgb
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Project1.mpp")
    options = ImageSaveOptions(SaveFileFormat.TIFF)
    options.horizontal_resolution = 72
    options.vertical_resolution = 72
    options.pixel_format = PixelFormat.FORMAT_24BPP_RGB
    project.save(output_dir / "RenderProjectDataToFormat24bppRgb_out.tif", options)
    # ExEnd:RenderProjectDataToFormat24BppRgb


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
