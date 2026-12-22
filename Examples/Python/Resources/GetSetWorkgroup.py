"""Set and read the resource's workgroup property.

Source: Examples/CSharp/ExRsc.cs, GetSetWorkgroup.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc, WorkGroupType


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.WORKGROUP] = WorkGroupType.EMAIL
    print(f"Workgroup: {resource[Rsc.WORKGROUP]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
