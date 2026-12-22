"""Read MPP and save as XML.

Source: Examples/CSharp/ExProject.cs, ReadProjectFiles.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:ReadProjectFiles
    project = Project(data_dir / "ReadProjectFiles.mpp")
    project.save(output_dir / "ReadProjectFiles_out.xml", SaveFileFormat.XML)
    # ExEnd:ReadProjectFiles


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
