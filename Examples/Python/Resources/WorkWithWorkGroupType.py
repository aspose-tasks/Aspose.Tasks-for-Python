"""Set the work group of a resource.

Source: Examples/CSharp/ExWorkGroupType.cs, WorkWithWorkGroupType.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc, WorkGroupType


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.WORKGROUP] = WorkGroupType.WEB
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
