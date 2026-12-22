"""Remove embedded OLE objects from a project.

Source: Examples/CSharp/ExOleObject.cs, ClearOleObjects.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        project = Project(data_dir / "TaskImage2010.mpp")
        project.ole_objects.clear()
        project.save(output_dir / "ClearedProject.mpp")
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
