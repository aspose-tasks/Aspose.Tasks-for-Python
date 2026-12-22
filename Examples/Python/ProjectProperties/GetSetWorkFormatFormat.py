"""Read the project work format and create a work value.

Source: Examples/CSharp/ExPrj.cs, GetSetWorkFormatFormat.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Blank2010.mpp")
    print(f"Project's work format: {project[Prj.WORK_FORMAT]}")
    work = project.get_work(2)
    print(f"Work: {work.time_span}")
    print(f"Time unit: {work.time_unit}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
