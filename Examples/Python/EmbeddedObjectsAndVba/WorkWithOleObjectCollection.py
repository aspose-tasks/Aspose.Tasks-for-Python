"""Extract embedded documents to files.

Source: Examples/CSharp/ExOleObjectCollection.cs, WorkWithOleObjectCollection.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    project = Project(data_dir / "Embedded.mpp")
    extensions = {
        "RTF": "_rtfFile_out.rtf",
        "MSWordDoc": "_wordFile_out.docx",
        "ExcelML12": "_excelFile_out.xlsx",
    }
    for ole_object in project.ole_objects:
        if ole_object.file_format not in extensions:
            continue
        path = output_dir / ("EmbeddedContent_" + extensions[ole_object.file_format])
        path.write_bytes(bytes(ole_object.content))
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
