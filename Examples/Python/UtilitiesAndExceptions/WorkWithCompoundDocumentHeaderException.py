"""Handle an invalid compound document header.

Source: Examples/CSharp/ExCompoundDocumentHeaderException.cs, WorkWithCompoundDocumentHeaderException.
"""
from pathlib import Path
from aspose.tasks import CompoundDocumentHeaderException, Prj, Project


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    try:
        project = Project(data_dir / "Project1.mpp")
        print(f"Project Name: {project[Prj.NAME]}")
    except CompoundDocumentHeaderException as error:
        print(error)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
