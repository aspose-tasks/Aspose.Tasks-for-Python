"""Select a project by UID in a Primavera XML file.

Source: Examples/CSharp/ExPrimaveraRead.cs, ReadXmlFileWithMultipleProjects1.
"""
from pathlib import Path
from aspose.tasks import Prj, PrimaveraReadOptions, Project


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    options = PrimaveraReadOptions()
    options.project_uid = 3881
    project = Project(data_dir / "PrimaveraProject.xml", options)
    print(project[Prj.NAME])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
