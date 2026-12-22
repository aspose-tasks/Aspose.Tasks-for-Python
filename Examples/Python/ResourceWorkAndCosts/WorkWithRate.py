"""Configure resource rates.

Source: Examples/CSharp/ExRate.cs, WorkWithRate.
"""
from pathlib import Path
from datetime import datetime

from decimal import Decimal

from aspose.tasks import Project, RateFormatType, RateType, ResourceType, Rsc, TimeUnitType


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project1.mpp")
    resource = project.resources.add("Resource 1")
    resource[Rsc.TYPE] = ResourceType.WORK
    resource[Rsc.WORK] = project.get_duration(2, TimeUnitType.HOUR)
    resource[Rsc.STANDARD_RATE] = Decimal("20")
    rate1 = resource.rates.add(datetime(2019, 1, 1, 8))
    rate1.rate_table = RateType.A
    rate1.rates_from = datetime(2019, 1, 1, 8)
    rate1.rates_to = datetime(2019, 11, 11, 17)
    rate1.standard_rate = Decimal("5")
    rate1.standard_rate_format = RateFormatType.HOUR
    rate1.overtime_rate = Decimal("10")
    rate1.overtime_rate_format = RateFormatType.HOUR
    rate2 = resource.rates.add(datetime(2019, 11, 12, 8))
    rate2.rates_to = datetime(2019, 12, 31, 17)
    rate2.standard_rate = Decimal("10")
    rate2.standard_rate_format = RateFormatType.HOUR
    rate2.cost_per_use = Decimal("2")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
