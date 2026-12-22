"""Read custom field values according to their type.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, ReadTaskExtendedAttributes.
"""
from pathlib import Path
from aspose.tasks import CustomFieldType, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadTaskExtendedAttributes
    project = Project(data_dir / "ReadTaskExtendedAttributes.mpp")
    for task in project.root_task.children:
        for attribute in task.extended_attributes:
            print(attribute.field_id)
            print(attribute.value_guid)
            kind = attribute.attribute_definition.cf_type
            if kind in (CustomFieldType.DATE, CustomFieldType.START, CustomFieldType.FINISH):
                print(attribute.date_value)
            elif kind == CustomFieldType.TEXT:
                print(attribute.text_value)
            elif kind == CustomFieldType.DURATION:
                print(attribute.duration_value)
            elif kind in (CustomFieldType.COST, CustomFieldType.NUMBER):
                print(attribute.numeric_value)
            elif kind == CustomFieldType.FLAG:
                print(attribute.flag_value)
            else:
                return
    # ExEnd:ReadTaskExtendedAttributes


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
