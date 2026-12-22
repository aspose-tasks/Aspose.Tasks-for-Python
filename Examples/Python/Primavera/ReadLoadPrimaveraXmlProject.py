"""Load a specific Primavera project.

Source: Examples/CSharp/ExPrimaveraXmlReader.cs, ReadLoadPrimaveraXmlProject.
"""
from pathlib import Path
from aspose.tasks import PrimaveraXmlReader
from aspose.tasks import Prj


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    reader = PrimaveraXmlReader(data_dir / "PrimaveraProject.xml")
    project = reader.load_project(3882)
    print(project[Prj.NAME])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
