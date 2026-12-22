"""Read OLE object metadata and its first ten bytes.

Source: Examples/CSharp/ExOleObject.cs, WorkWithOleObject.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "TaskImage2010.mpp")
    ole_objects = list(project.ole_objects)
    print(f"Ole Objects Count: {len(ole_objects)}")
    for ole_object in ole_objects:
        print(f" Id: {ole_object.id}")
        print(f" Name: {ole_object.name}")
        print(f" DisplayAsIcon: {ole_object.display_as_icon}")
        print(f" Application Name: {ole_object.application_name}")
        print(f" File Format: {ole_object.file_format}")
        print(f" Label: {ole_object.label}")
        print(f" Full Path: {ole_object.full_path}")
        print(f" Is Linked: {ole_object.linked}")
        print(f" View Name: {ole_object.view.name}")
        print(" Content (first 10 bytes): " + ", ".join(map(str, ole_object.content[:10])))
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
