"""Set and read project working week properties.

Source: Examples/CSharp/ExPrj.cs, ReadWriteWeekdayProperties.
"""
from pathlib import Path
from aspose.tasks import DayType, Project, Prj


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "WriteWeekdayProperties.mpp")
    project[Prj.WEEK_START_DAY] = DayType.MONDAY
    project[Prj.DAYS_PER_MONTH] = 24
    project[Prj.MINUTES_PER_DAY] = 540
    project[Prj.MINUTES_PER_WEEK] = 3240
    print(f"Week Start Date: {project[Prj.WEEK_START_DAY]}")
    print(f"Days Per Month: {project[Prj.DAYS_PER_MONTH]}")
    print(f"Minutes Per Day: {project[Prj.MINUTES_PER_DAY]}")
    print(f"Minutes Per Week: {project[Prj.MINUTES_PER_WEEK]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
