"""Manipulate resource availability period collections.

Source: Examples/CSharp/ExAvailabilityPeriodCollection.cs, WorkWithAvailabilityPeriodCollection.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import AvailabilityPeriod, Project, Rsc


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    def make_period(year, units):
        period = AvailabilityPeriod()
        period.available_from = datetime(year, 1, 1)
        period.available_to = datetime(year, 12, 12)
        period.available_units = units
        return period

    project = Project(data_dir / "UpdateResourceData.mpp")
    resource = project.resources.get_by_id(1)
    periods = resource.availability_periods
    periods.clear()
    periods.append(make_period(2012, 0.99))
    periods.append(make_period(2014, 0.94))
    period2013 = make_period(2013, 0.81)
    if period2013 not in periods:
        periods.insert(1, period2013)

    print(f"Count of availability periods: {len(periods)}")
    for period in periods:
        print(f"Available From: {period.available_from}")
        print(f"Available To: {period.available_to}")
        print(f"Available Units: {period.available_units}\n")

    other_resource = project.resources.get_by_id(2)
    other_periods = other_resource.availability_periods
    other_periods.clear()
    other_periods.extend(list(periods))

    for period in (make_period(2015, 0.50), make_period(2016, 0.53)):
        if period not in other_periods:
            other_periods.append(period)
    other_periods[len(other_periods) - 2].available_units = 0.90
    other_periods.remove(period2013)
    del other_periods[0]

    print(f"Print resource availability periods of the resource: {other_resource[Rsc.NAME]}")
    print(f"Count of availability periods: {len(periods)}")
    for period in periods:
        print(f"Available From: {period.available_from}")
        print(f"Available To: {period.available_to}")
        print(f"Available Units: {period.available_units}\n")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
