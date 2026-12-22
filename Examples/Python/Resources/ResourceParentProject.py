"""Use the resource's parent project.

Source: Examples/CSharp/ExResource.cs, ResourceParentProject.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.WORK] = resource.parent_project.get_work(1)
    print(resource[Rsc.WORK])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
