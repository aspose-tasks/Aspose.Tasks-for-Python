"""Insert, edit and remove table fields.

Source: Examples/CSharp/ExTableFieldCollection.cs, WorkWithTableFieldCollection.
"""
from pathlib import Path
from aspose.tasks import Prj, Project, TableField


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    for delete_one_by_one in (True, False):
        project = Project(data_dir / "Project1.mpp")
        for table in project.tables:
            print(f"Table name: {table.name}")
            print(f"Print table fields of {project[Prj.NAME]} project.")
            print(f"Table count: {len(table.table_fields)}")
            for field in table.table_fields:
                print(f"Field Title: {field.title}")
                print(f"Field Field: {field.field.name}\n")
        table = list(project.tables)[0]
        field = TableField()
        field.title = "New Table Field"
        table.table_fields.append(field)
        field2 = TableField()
        field2.title = "New Table Field 2"
        index = table.table_fields.index(field)
        table.table_fields.insert(index, field2)
        table.table_fields[index].wrap_header = True
        print(f"The collection contains the new table field?: {field in table.table_fields}")
        del table.table_fields[index]
        if delete_one_by_one:
            for item in list(table.table_fields):
                table.table_fields.remove(item)
        else:
            table.table_fields.clear()
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
