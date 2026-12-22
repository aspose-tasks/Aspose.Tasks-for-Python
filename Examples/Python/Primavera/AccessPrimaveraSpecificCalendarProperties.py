"""Read Primavera calendar hours.

Source: Examples/CSharp/ExPrimaveraRead.cs, AccessPrimaveraSpecificCalendarProperties.
"""
from pathlib import Path
from aspose.tasks import PrimaveraReadOptions, Project


def run(output_dir: Path):
    # ExStart:AccessPrimaveraSpecificCalendarProperties
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    options = PrimaveraReadOptions()
    options.project_uid = 4861
    project = Project(data_dir / "ScheduleOptions.xer", options)
    calendar = project.calendars.get_by_uid(178)
    print(f"Hours per day in '{calendar.name}' : {calendar.primavera_properties.hours_per_day}")
    # ExEnd:AccessPrimaveraSpecificCalendarProperties


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
