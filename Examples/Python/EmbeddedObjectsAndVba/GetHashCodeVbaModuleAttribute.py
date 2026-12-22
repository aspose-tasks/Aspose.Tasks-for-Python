"""Read the hashes of VBA module attributes.

Source: Examples/CSharp/ExVbaModuleAttribute.cs, GetHashCodeVbaModuleAttribute.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "VbaProject.mpp")
    module = list(project.vba_project.modules)[0]
    attribute1 = list(module.attributes)[0]
    attribute2 = list(module.attributes)[0]
    print("Hash codes of VBA module attributes are based on key and value hash codes.")
    print(f"VBA module attribute 1 Hash Code: {hash(attribute1)}")
    print(f"VBA module attribute 2 Hash Code: {hash(attribute2)}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
