"""Create an outline code definition.

Source: Examples/CSharp/ExOutlineCodeDefinition.cs, CheckOutlineCodeIdUniqueness.
"""
from pathlib import Path
from aspose.tasks import ExtendedAttributeTask, OutlineCodeDefinition, OutlineValue, OutlineValueType, Project, MaskType, OutlineMask


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:CheckOutlineCodeIdUniqueness
    project = Project(data_dir / "OutlineValues2010.mpp")
    definition = OutlineCodeDefinition()
    definition.field_id = str(int(ExtendedAttributeTask.OUTLINE_CODE7))
    definition.field_name = "Outline Code1"
    definition.guid = "e6afac06-0d86-4359-a96c-db705e3d2ca8"
    definition.leaf_only = False
    definition.alias = "My Outline Code"
    definition.phonetic_alias = "Outline Code"
    definition.all_levels_required = True
    definition.enterprise = False
    definition.enterprise_outline_code_alias = 0
    mask = OutlineMask()
    mask.type = MaskType.CHARACTERS
    definition.masks.append(mask)
    definition.only_table_values_allowed = False
    definition.resource_substitution_enabled = False
    definition.show_indent = False
    project.outline_codes.append(definition)
    value = OutlineValue()
    value.value = "Text value 1"
    value.value_id = 1
    value.type = OutlineValueType.TEXT
    value.description = "Text value descr 1"
    definition.values.append(value)
    # ExEnd:CheckOutlineCodeIdUniqueness


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
