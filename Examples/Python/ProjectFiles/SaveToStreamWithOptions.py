"""Save an image to a Python binary stream.

Source: Examples/CSharp/ExProject.cs, SaveToStreamWithOptions.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import ImageSaveOptions, SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:CreateEmptyProjectToSaveToStreamWithImageOptions
    project = Project()
    with (output_dir / "EmptyProjectSaveStream_out.png").open("wb") as stream:
        options = ImageSaveOptions(SaveFileFormat.PNG)
        project.save(stream, options)
    # ExEnd:CreateEmptyProjectToSaveToStreamWithImageOptions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
