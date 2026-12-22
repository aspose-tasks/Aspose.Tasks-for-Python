"""Read an XML project from a Python stream.

Source: Examples/CSharp/ExProject.cs, ReadProjectFileFromStream.
"""
from pathlib import Path
from aspose.tasks import OperationNotSupportedError, Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:ReadProjectFileFromStream
        with (data_dir / "Project.xml").open("rb") as stream:
            project = Project(stream)
            project.save(output_dir / "ReadProjectFileFromStream_out.xml", SaveFileFormat.XML)
        # ExEnd:ReadProjectFileFromStream
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
