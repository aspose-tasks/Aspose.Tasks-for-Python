"""Set the hyperlink of a resource.

Source: Examples/CSharp/ExRsc.cs, GetSetHyperlink.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.HYPERLINK] = "Click to visit our site"
    resource[Rsc.HYPERLINK_ADDRESS] = "https://products.aspose.com"
    resource[Rsc.HYPERLINK_SUB_ADDRESS] = "/total/net"
    print(f"Hyperlink: {resource[Rsc.HYPERLINK]}")
    print(f"Hyperlink Address: {resource[Rsc.HYPERLINK_ADDRESS]}")
    print(f"Hyperlink Sub Address: {resource[Rsc.HYPERLINK_SUB_ADDRESS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
