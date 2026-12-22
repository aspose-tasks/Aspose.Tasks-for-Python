"""Add and sort project resources by name.

Source: Examples/CSharp/ExProject.cs, CreateResources.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    project = Project(data_dir / "project-sort.mpp")
    project.resources.add("Rsc")
    for resource in sorted(project.resources, key=lambda resource: (not bool(resource[Rsc.NAME]), resource[Rsc.NAME] or "")):
        print(resource)
    project.save(output_dir / "CreateResources_out.xml", SaveFileFormat.XML)


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
