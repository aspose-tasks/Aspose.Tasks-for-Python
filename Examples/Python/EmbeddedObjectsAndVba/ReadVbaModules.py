"""Read VBA module names and source code.

Source: Examples/CSharp/ExVbaModule.cs, ReadModulesInformation.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "VbaProject.mpp")
    modules = project.vba_project.modules
    print(f"Total Modules Count: {len(modules)}")
    for module in modules:
        print(f"Module Name: {module.name}")
        print(f"Source Code: {module.source_code}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
