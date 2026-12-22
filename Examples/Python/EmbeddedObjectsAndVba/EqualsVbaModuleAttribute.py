"""Compare VBA module attributes.

Source: Examples/CSharp/ExVbaModuleAttribute.cs, EqualsVbaModuleAttribute.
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
    print(f"Module attribute 1 Key: {attribute1.key}, Value: {attribute1.value}")
    print(f"Module attribute 2 Key: {attribute2.key}, Value: {attribute2.value}")
    print(f"Are module attributes equal: {attribute1 == attribute2}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
