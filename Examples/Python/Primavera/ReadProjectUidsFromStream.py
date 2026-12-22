"""Read Primavera project UIDs from a stream.

Source: Examples/CSharp/ExPrimaveraXmlReader.cs, ReadProjectUidsFromStream.
"""
from pathlib import Path
from aspose.tasks import PrimaveraXmlReader


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    with (data_dir / "primavera.xml").open("rb") as stream:
        reader = PrimaveraXmlReader(stream)
        for uid in reader.get_project_uids():
            print(f"Project UID: {uid}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
