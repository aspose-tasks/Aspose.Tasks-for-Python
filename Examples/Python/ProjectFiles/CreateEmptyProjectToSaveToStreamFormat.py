"""Save XML to a binary stream.

Source: Examples/CSharp/ExProject.cs, CreateEmptyProjectToSaveToStreamFormat.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:CreateEmptyProjectToSaveToStream
    project = Project()
    with (output_dir / "EmptyProjectSaveStream_out.xml").open("wb") as stream:
        project.save(stream, SaveFileFormat.XML)
    # ExEnd:CreateEmptyProjectToSaveToStream


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
