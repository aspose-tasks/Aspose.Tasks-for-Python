"""Read base calendars assigned to resources.

Source: Examples/CSharp/ExCalendar.cs, GetBaseResourceCalendar.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:GetBaseResourceCalendar
    project = Project(data_dir / "ResourceCalendar.mpp")
    resource = project.resources.add("Resource1")
    calendar = project.calendars.add("Resource1")
    resource[Rsc.CALENDAR] = calendar
    for resource in project.resources:
        name = resource[Rsc.NAME]
        if name is None:
            continue
        calendar = resource[Rsc.CALENDAR]
        if calendar is None:
            print(f"{name}: no assigned calendar")
            continue
        print(calendar.name if calendar.is_base_calendar else calendar.base_calendar.name)
    # ExEnd:GetBaseResourceCalendar


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
