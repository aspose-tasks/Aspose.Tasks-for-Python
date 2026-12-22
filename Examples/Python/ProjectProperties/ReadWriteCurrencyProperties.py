"""Set and read the project's currency properties.

Source: Examples/CSharp/ExPrj.cs, ReadWriteCurrencyProperties.
"""
from pathlib import Path
from aspose.tasks import CurrencySymbolPositionType, Project, Prj
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "WriteCurrencyProperties.mpp")
    project[Prj.CURRENCY_CODE] = "AUD"
    project[Prj.CURRENCY_DIGITS] = 2
    project[Prj.CURRENCY_SYMBOL] = "$"
    project[Prj.CURRENCY_SYMBOL_POSITION] = CurrencySymbolPositionType.AFTER
    print(f"Currency Code: {project[Prj.CURRENCY_CODE]}")
    print(f"Currency Digits: {project[Prj.CURRENCY_DIGITS]}")
    print(f"Currency Symbol: {project[Prj.CURRENCY_SYMBOL]}")
    print(f"Currency Symbol Position: {project[Prj.CURRENCY_SYMBOL_POSITION]}")
    project.save(output_dir / "WriteCurrencyProperties_out.xml", SaveFileFormat.XML)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
