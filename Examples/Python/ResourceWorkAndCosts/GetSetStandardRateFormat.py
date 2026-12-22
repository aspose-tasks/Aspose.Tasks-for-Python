"""Set and read the resource's standard rate format property.

Source: Examples/CSharp/ExRsc.cs, GetSetStandardRateFormat.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc, RateFormatType


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.STANDARD_RATE_FORMAT] = RateFormatType.HOUR
    print(f"Standard Rate Format: {resource[Rsc.STANDARD_RATE_FORMAT]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
