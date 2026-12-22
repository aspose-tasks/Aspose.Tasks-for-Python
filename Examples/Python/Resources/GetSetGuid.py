"""Set and read the resource's guid property.

Source: Examples/CSharp/ExRsc.cs, GetSetGuid.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.GUID] = "1385689c-2dd1-4114-935b-054beb6fbbbe"
    print(f"Guid: {resource[Rsc.GUID]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
