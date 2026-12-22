"""Calculate finish using a timedelta.

Source: Examples/CSharp/ExCalendar.cs, GetFinishDateByStartAndWork2.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:GetFinishDateByStartAndWork
    project = Project(data_dir / "Blank2010.mpp")
    calendar = project.calendars.get_by_name("Standard")
    start = datetime(2017, 10, 26, 8)
    work = project.get_work(7)
    finish = calendar.get_finish_date_by_start_and_work(start, work.time_span)
    print(f"Task start date: {start}")
    print(f"Task work: {work}")
    print(f"Task finish date: {finish}")
    # ExEnd:GetFinishDateByStartAndWork


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
