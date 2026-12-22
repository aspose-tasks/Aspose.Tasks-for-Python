"""Render a new project to a binary stream.

Source: Examples/CSharp/SavingOptions/ExImageSaveOptions.cs, SaveToStreamWithOptions.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import ImageSaveOptions, SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:SaveToStreamWithOptions
    project = Project()
    # Preserve the original output filename, although the content is PNG.
    with (output_dir / "EmptyProjectSaveStream_out.xml").open("wb") as stream:
        options = ImageSaveOptions(SaveFileFormat.PNG)
        project.save(stream, options)
    # ExEnd:SaveToStreamWithOptions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
