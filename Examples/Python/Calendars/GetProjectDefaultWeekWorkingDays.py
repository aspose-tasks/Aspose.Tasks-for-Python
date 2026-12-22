"""Read default working days.

Source: Examples/CSharp/ExProject.cs, GetProjectDefaultWeekWorkingDays.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:GetProjectDefaultWeekWorkingDays
    project = Project(data_dir / "Project2003.mpp")
    for day in project.default_week_working_days:
        print(f"From: {day.from_date}")
        print(f"To: {day.to_date}")
        print(f"Day type: {day.day_type.name}")
        print(f"Is day working: {day.day_working}")
    # ExEnd:GetProjectDefaultWeekWorkingDays


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
