"""Read XML project file information.

Source: Examples/CSharp/ExProject.cs, ImportDataFromXMLFileFormats2.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ImportDataFromXMLFileFormats
    with (data_dir / "Project.xml").open("rb") as stream:
        info = Project.get_project_file_info(stream)
    print(f"CanRead: {info.can_read}")
    print(f"ProjectApplicationInfo: {info.project_application_info}")
    print(f"ProjectFileFormat: {info.project_file_format}")
    # ExEnd:ImportDataFromXMLFileFormats


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
