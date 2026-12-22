"""Select a Primavera project by UID.

Source: Examples/CSharp/ExProject.cs, ReadXMLFileWithMultipleProjects1.
"""
from pathlib import Path
from aspose.tasks import Project, Prj, PrimaveraReadOptions


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadXMLFileWithMultipleProjects
    options = PrimaveraReadOptions()
    options.project_uid = 4557
    project = Project(data_dir / "Project.xml", options)
    print(project[Prj.NAME])
    # ExEnd:ReadXMLFileWithMultipleProjects


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
