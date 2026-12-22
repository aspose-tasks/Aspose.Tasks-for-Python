"""Copy project data without copying view data.

Source: Examples/CSharp/ExCopyOptions.cs, WorkWithCopyOptions.
"""
from pathlib import Path
from shutil import copy2

from aspose.tasks import CopyToOptions, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:ProjectCopyingWithOptions
    project = Project(data_dir / "CopyToProjectEmpty.xml")
    destination = output_dir / "ProjectCopying_out.mpp"
    copy2(data_dir / "CopyToProjectEmpty.mpp", destination)
    mpp_project = Project(destination)
    options = CopyToOptions()
    options.copy_view_data = False
    project.copy_to(mpp_project, options)
    # ExEnd:ProjectCopyingWithOptions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
