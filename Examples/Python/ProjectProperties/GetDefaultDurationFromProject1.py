"""Create a duration using the project's default unit.

Source: Examples/CSharp/ExProject.cs, GetDefaultDurationFromProject1.
"""
from pathlib import Path
from aspose.tasks import Prj, Project


def run(output_dir: Path):
    # ExStart:GetDefaultDurationFromProject
    project = Project()
    duration = project.get_duration(1)
    print(f"Default project duration time unit type: {project[Prj.DURATION_FORMAT].name}")
    print(f"Created duration time unit type: {duration.time_unit.name}")
    # ExEnd:GetDefaultDurationFromProject


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
