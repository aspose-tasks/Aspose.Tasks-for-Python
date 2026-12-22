"""Set and read fiscal year properties.

Source: Examples/CSharp/ExPrj.cs, ReadWriteFiscalYearProperties.
"""
from pathlib import Path
from aspose.tasks import Month, Project, Prj


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "WriteFiscalYearProperties.mpp")
    project[Prj.FY_START_DATE] = Month.JULY
    project[Prj.FISCAL_YEAR_START] = True
    print(f"Fiscal Year Start Date: {project[Prj.FY_START_DATE]}")
    print(f"Fiscal Year Numbering: {project[Prj.FISCAL_YEAR_START]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
