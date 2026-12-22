"""Read the project list and load a selected Primavera XER project.

Source: Examples/CSharp/ExPrimaveraXerReader.cs, ReadProjectInfosFromXerFile.
"""
from pathlib import Path
from aspose.tasks import PrimaveraXerReader, Prj


def run(output_dir: Path):
    # ExStart:ReadProjectInfosFromXerFile
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    reader = PrimaveraXerReader(data_dir / "MultiprojectWithExternal.xer")
    for info in reader.get_project_infos():
        print(f"{info.uid} - '{info.name}' - {info.export_flag}")
    project = reader.load_project(5494)
    print(f"Loaded project '{project[Prj.NAME]}' with Uid {project[Prj.UID]}")
    # ExEnd:ReadProjectInfosFromXerFile


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
