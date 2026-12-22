"""Skip the root resource when iterating.

Source: Examples/CSharp/ExResource.cs, IterateOverNonRootResources.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:IterateOverNonRootResources
    project = Project(data_dir / "ResourceCosts.mpp")
    for resource in project.resources:
        if resource.is_root:
            continue
        print(resource[Rsc.NAME])
    # ExEnd:IterateOverNonRootResources


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
