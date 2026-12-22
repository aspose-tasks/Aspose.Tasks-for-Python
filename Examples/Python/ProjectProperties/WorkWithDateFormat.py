"""Customize dates when exporting a project.

Source: Examples/CSharp/ExDateFormat.cs, WorkWithDateFormat.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import DateFormat, Prj, Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:CustomizeDateFormats
    project = Project(data_dir / "CreateProject2.mpp")
    project[Prj.START_DATE] = datetime(2014, 9, 22)

    project[Prj.DATE_FORMAT] = DateFormat.DATE_MMMM_DD_YYYY
    project.save(output_dir / "CustomizeDateFormats1_out.pdf", SaveFileFormat.PDF)
    project[Prj.DATE_FORMAT] = DateFormat.DATE_DD_MM_YYYY
    project.save(output_dir / "CustomizeDateFormats2_out.pdf", SaveFileFormat.PDF)
    # ExEnd:CustomizeDateFormats


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
