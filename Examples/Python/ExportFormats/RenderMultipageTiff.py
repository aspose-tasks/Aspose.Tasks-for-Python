"""Render a multipage TIFF with RLE compression.

Source: Examples/CSharp/ExTiffCompression.cs, RenderMultipageTiff.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import ImageSaveOptions, SaveFileFormat, TiffCompression


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Project2.mpp")
    options = ImageSaveOptions(SaveFileFormat.TIFF)
    options.tiff_compression = TiffCompression.RLE
    project.save(output_dir / "RenderMultipageTIFF_comp_rle_out.tif", options)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
