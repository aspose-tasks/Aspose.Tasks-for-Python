"""Read VBA module source code without executing it.

Source: Examples/CSharp/ExVbaProject.cs, ReadModulesInformation.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadModulesInformation
    project = Project(data_dir / "VbaProject.mpp")
    print(f"Total Modules Count: {len(project.vba_project.modules)}")
    for module in project.vba_project.modules:
        print(f"Module Name: {module.name}")
        print(f"Source Code: {module.source_code}")
    # ExEnd:ReadModulesInformation


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
