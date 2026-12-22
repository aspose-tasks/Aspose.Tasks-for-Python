"""Work with rate tables as Python mappings.

Source: Examples/CSharp/ExRateCollection.cs, WorkWithRateCollection.
"""
from pathlib import Path
from datetime import datetime

from decimal import Decimal

from aspose.tasks import Project, RateFormatType, RateType, ResourceType, Rsc, TimeUnitType


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project1.mpp")
    resource = project.resources.add("Test Resource 1")
    resource[Rsc.TYPE] = ResourceType.WORK
    resource[Rsc.WORK] = project.get_duration(2, TimeUnitType.HOUR)
    resource[Rsc.STANDARD_RATE] = Decimal("20")
    rate1 = resource.rates.add(datetime(2019, 1, 1, 8))
    rate1.rates_to = datetime(2019, 11, 11, 17)
    rate1.standard_rate = Decimal("5")
    rate1.standard_rate_format = RateFormatType.HOUR
    rate2 = resource.rates.add(datetime(2019, 11, 12, 8), RateType.B)
    rate2.rates_to = datetime(2019, 12, 31, 17)
    rate2.standard_rate = Decimal("10")
    rate2.standard_rate_format = RateFormatType.HOUR
    rates = resource.rates
    print(f"Print rates of '{rates.parent_resource[Rsc.NAME]}' resource:")
    print(f"Count of rates: {len(rates)}")
    for by_date in rates.values():
        for rate in by_date.values():
            print(f"Rates From: {rate.rates_from}")
            print(f"Rates To: {rate.rates_to}")
            print(f"Rate Table: {rate.rate_table.name}\n")
    rate_to_update = rates[RateType.B][datetime(2019, 11, 12, 8)]
    rate_to_update.rates_to = datetime(2020, 12, 31, 17)
    print(f"Rates From: {rate_to_update.rates_from}")
    print(f"Rates To: {rate_to_update.rates_to}")
    for rate in list(rates.to_list(RateType.A)):
        rates.remove(rate)
    print("Iterate over the rates after removing type A:")
    for rate in rates.to_list():
        print(f"Rates From: {rate.rates_from}")
        print(f"Rates To: {rate.rates_to}")
        print(f"Rate Table: {rate.rate_table.name}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
