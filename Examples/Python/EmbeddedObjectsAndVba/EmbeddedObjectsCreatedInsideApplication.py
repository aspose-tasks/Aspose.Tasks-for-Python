"""Extract embedded OLE objects without opening them.

Source: Examples/CSharp/ExProject.cs, EmbeddedObjectsCreatedInsideApplication.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:EmbeddedObjectsCreatedInsideApplication
        extensions = {"RTF": "_rtfFile_out.rtf", "MSWordDoc": "_wordFile_out.docx", "ExcelML12": "_excelFile_out.xlsx"}
        project = Project(data_dir / "Embedded.mpp")
        for item in project.ole_objects:
            if item.file_format not in extensions:
                continue
            destination = output_dir / ("EmbeddedContent_" + extensions[item.file_format])
            destination.write_bytes(bytes(item.content))
        # ExEnd:EmbeddedObjectsCreatedInsideApplication
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
