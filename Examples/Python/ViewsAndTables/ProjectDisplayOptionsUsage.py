"""Disable scheduling warnings.

Source: Examples/CSharp/ExProject.cs, ProjectDisplayOptionsUsage.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ProjectDisplayOptionsUsage
    project = Project(data_dir / "Blank2010.mpp")
    project.display_options.show_task_schedule_warnings = False
    # ExEnd:ProjectDisplayOptionsUsage


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
