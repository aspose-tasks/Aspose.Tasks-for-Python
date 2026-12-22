"""Save resource data as a semicolon-delimited UTF-16 CSV.

Source: Examples/CSharp/ExCsvOptions.cs, WorkWithCsvOptions.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError
from aspose.tasks.saving import CsvOptions, CsvTextDelimiter, DataCategory


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
        options = CsvOptions()
        options.data_category = DataCategory.RESOURCES
        options.text_delimiter = CsvTextDelimiter.SEMICOLON
        options.encoding = "utf-16"
        options.include_headers = True
        project.save(output_dir / "WorkWithCsvOptions_out.csv", options)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
