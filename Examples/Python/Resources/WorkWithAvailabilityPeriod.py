"""Create availability periods for a resource.

Source: Examples/CSharp/ExAvailabilityPeriod.cs, WorkWithAvailabilityPeriod.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import AvailabilityPeriod, Project


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Work Resource")

    for start, finish, units in (
        (datetime(2011, 12, 12), datetime(2013, 12, 12), 0.99),
        (datetime(2013, 12, 12), datetime(2015, 12, 12), 0.94),
    ):
        period = AvailabilityPeriod()
        period.available_from = start
        period.available_to = finish
        period.available_units = units
        resource.availability_periods.append(period)

    for period in resource.availability_periods:
        print(f"Available From: {period.available_from}")
        print(f"Available To: {period.available_to}")
        print(f"Available Units: {period.available_units}\n")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
