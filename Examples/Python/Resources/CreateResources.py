"""Create a project resource.

Source: Examples/CSharp/ExResource.cs, CreateResources.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:CreateResources
    project = Project()
    project.resources.add("Resource")
    project.save(output_dir / "CreateResources_out.xml", SaveFileFormat.XML)
    # ExEnd:CreateResources


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
