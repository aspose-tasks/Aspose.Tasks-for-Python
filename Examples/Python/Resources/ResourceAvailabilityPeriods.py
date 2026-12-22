"""Set resource availability.

Source: Examples/CSharp/ExResource.cs, ResourceAvailabilityPeriods.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import AvailabilityPeriod, Project


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    for day, units in ((1, 2.0), (2, 3.0)):
        period = AvailabilityPeriod()
        period.available_from = datetime(2020, 4, day, 8)
        period.available_to = datetime(2020, 4, day, 17)
        period.available_units = units
        resource.availability_periods.append(period)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
