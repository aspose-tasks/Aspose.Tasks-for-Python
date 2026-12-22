"""Configure the currency symbol position.

Source: Examples/CSharp/ExCurrencySymbolPositionType.cs, WorkWithCurrencySymbolPositionType.
"""
from pathlib import Path
from aspose.tasks import CurrencySymbolPositionType, Prj, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project2.mpp")
    # Place the currency symbol before the amount, without a space.
    project[Prj.CURRENCY_SYMBOL_POSITION] = CurrencySymbolPositionType.BEFORE
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
