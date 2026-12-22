"""Add, enumerate and clear tables using both removal methods.

Source: Examples/CSharp/ExTableCollection.cs, WorkWithTableCollection.
"""
from pathlib import Path
from aspose.tasks import Prj, Project, Table


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    # Exercise both values of the original parameterized C# example.
    for delete_one_by_one in (True, False):
        project = Project(data_dir / "Project1.mpp")
        print(f"Print tables of {project[Prj.NAME]} project.")
        print(f"Table count: {len(project.tables)}")
        for table in project.tables:
            print(f"Name: {table.name}")
            print("Fields:")
            for field in table.table_fields:
                print(f"    {field.field.name} - '{field.title}' - {field.width}")
        table_to_add = Table()
        table_to_add.name = "New Table"
        table_to_add.show_in_menu = True
        project.tables.append(table_to_add)
        print(f"The collection contains the new table?: {table_to_add in project.tables}")
        if delete_one_by_one:
            for table in list(project.tables):
                project.tables.remove(table)
        else:
            project.tables.clear()
        for table in list(project.tables):
            print(f"Name: {table.name}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
