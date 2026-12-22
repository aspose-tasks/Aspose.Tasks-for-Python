"""Configure view table properties.

Source: Examples/CSharp/ExTable.cs, WorkWithTable.
"""
from pathlib import Path
from aspose.tasks import DateFormat, OperationNotSupportedError, Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:WorkWithTableFields
        project = Project(data_dir / "Project1.mpp")
        table = list(project.tables)[0]
        print(f"Uid of the table: {table.uid}")
        print(f"Name of the table: {table.name}")
        print(f"Type of the table: {table.table_type.name}")
        table.adjust_header_row_height = True
        table.date_format = DateFormat.DATE_DD_MM_YYYY
        table.lock_first_column = True
        table.row_height = 10
        table.show_add_new_column = True
        table.show_in_menu = True
        project.save(output_dir / "WorkWithTable_out.mpp", SaveFileFormat.MPP)
        # ExEnd:WorkWithTableFields
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
