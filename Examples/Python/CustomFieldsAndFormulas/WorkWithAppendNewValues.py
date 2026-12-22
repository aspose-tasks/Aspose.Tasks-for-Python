"""Read extended attribute definition metadata.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, WorkWithAppendNewValues.
"""
from pathlib import Path
from aspose.tasks import CalculationType, Prj, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "MultipleOutlineValues2016.mpp")
    for definition in project.extended_attributes:
        for field in ("guid", "secondary_guid", "secondary_pid", "alias", "phonetics_alias", "field_id"):
            print(f"{field}: {getattr(definition, field)}")
        print(f"Project Name: {definition.parent_project[Prj.NAME]}")
        for field in ("append_new_values", "auto_roll_down", "calculation_type", "field_name", "user_def", "rollup_type"):
            print(f"{field}: {getattr(definition, field)}")
        if definition.calculation_type == CalculationType.LOOKUP:
            for field in ("default_guid", "element_type", "lookup_uid", "restrict_values", "max_multi_values", "valuelist_sort_order", "default"):
                print(f"  {field}: {getattr(definition, field)}")
            for value in definition.value_list:
                print(f"    Description: {value.description}\n    Value: {value.val}")
        print()
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
