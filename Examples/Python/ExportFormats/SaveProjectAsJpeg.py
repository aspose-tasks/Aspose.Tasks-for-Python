"""Set JPEG quality before rendering.

Source: Examples/CSharp/SavingOptions/ExImageSaveOptions.cs, SaveProjectAsJpeg.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import ImageSaveOptions, SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:SaveProjectAsJpeg
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "CreateProject2.mpp")
    options = ImageSaveOptions(SaveFileFormat.JPEG)
    options.jpeg_quality = 50
    project.save(output_dir / "SaveProjectAsJPEG_out.jpeg", options)
    # ExEnd:SaveProjectAsJpeg


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
