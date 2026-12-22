"""Read the project information in a Primavera XML file.

Source: Examples/CSharp/ExPrimaveraXmlReader.cs, ReadProjectInfosFromXmlFile.
"""
from pathlib import Path
from aspose.tasks import PrimaveraXmlReader


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    reader = PrimaveraXmlReader(data_dir / "MultiprojectWithExternal.xml")
    for info in reader.get_project_infos():
        print(f"{info.uid} - '{info.name}' - {info.export_flag}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
