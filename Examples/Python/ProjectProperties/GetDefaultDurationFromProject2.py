"""Create a duration in minutes.

Source: Examples/CSharp/ExProject.cs, GetDefaultDurationFromProject2.
"""
from pathlib import Path
from aspose.tasks import Project, TimeUnitType


def run(output_dir: Path):
    # ExStart:GetDefaultDurationFromProject
    project = Project()
    duration = project.get_duration(1, TimeUnitType.MINUTE)
    print(f"Created duration: {duration}")
    # ExEnd:GetDefaultDurationFromProject


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
