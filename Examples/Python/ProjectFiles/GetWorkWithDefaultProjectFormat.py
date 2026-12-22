"""Create work in the default project format.

Source: Examples/CSharp/ExProject.cs, GetWorkWithDefaultProjectFormat.
"""
from pathlib import Path
from aspose.tasks import Prj, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:GetWorkWithDefaultProjectFormat
    project = Project(data_dir / "Blank2010.mpp")
    print(f"Project's work format: {project[Prj.WORK_FORMAT].name}")
    work = project.get_work(2)
    print(f"Work: {work.time_span}")
    print(f"Time unit: {work.time_unit.name}")
    # ExEnd:GetWorkWithDefaultProjectFormat


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
