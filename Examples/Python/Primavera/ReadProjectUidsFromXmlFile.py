"""Read project UIDs from Primavera XML.

Source: Examples/CSharp/ExPrimaveraXmlReader.cs, ReadProjectUidsFromXmlFile.
"""
from pathlib import Path
from aspose.tasks import PrimaveraXmlReader


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    reader = PrimaveraXmlReader(data_dir / "primavera.xml")
    for uid in reader.get_project_uids():
        print(f"Project UID: {uid}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
