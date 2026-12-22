"""Print a resource's common information.

Source: Examples/CSharp/ExResource.cs, ResourceToString.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    print(resource)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
