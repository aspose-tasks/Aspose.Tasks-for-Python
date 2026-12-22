"""Create and read lookup values of four types.

Source: Examples/CSharp/ExValue.cs, WorkWithValue.
"""
from pathlib import Path
from datetime import datetime
from decimal import Decimal

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, TimeUnitType, Value


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "ReadTaskExtendedAttributes.mpp")
    for kind, field, alias, prop, values in (
        (CustomFieldType.TEXT, ExtendedAttributeTask.TEXT2, "Task Towns Name", "string_value", [(1, "Town1", "This is Town1", "Town One"), (2, "Town2", "This is Town2", "Town Two")]),
        (CustomFieldType.DURATION, ExtendedAttributeTask.DURATION1, "Custom Durations", "duration", [
            (3, project.get_duration(4, TimeUnitType.HOUR), "4 hours", "Four hours"),
            (4, project.get_duration(8, TimeUnitType.HOUR), "1 day", "One day"),
            (5, project.get_duration(1, TimeUnitType.HOUR), "1 hour", "One hour"),
            (6, project.get_duration(10, TimeUnitType.DAY), "10 days", "Ten days"),
        ]),
        (CustomFieldType.DATE, ExtendedAttributeTask.DATE1, "Custom Date", "date_time_value", [(7, datetime(2020, 4, 27, 8), "Start Date", "Start Date")]),
        (CustomFieldType.NUMBER, ExtendedAttributeTask.NUMBER1, "Number of tons", "numeric_value", [
            (8, Decimal("10"), "10 tons", "Ten tons"), (9, Decimal("20"), "20 tons", "Twenty tons"), (10, Decimal("30"), "30 tons", "Thirty tons"),
        ]),
    ):
        definition = ExtendedAttributeDefinition.create_lookup_task_definition(kind, field, alias)
        for uid, val, description, phonetic in values:
            value = Value()
            value.id = uid
            setattr(value, prop, val)
            value.description = description
            value.phonetic = phonetic
            definition.add_lookup_value(value)
        print(f"Iterate over {kind.name.lower()} lookup values:")
        for value in definition.value_list:
            print(f"Id: {value.id}\nGUID: {value.value_guid}\nValue: {value.val}")
            print(f"{prop}: {getattr(value, prop)}")
            print(f"Description: {value.description}\nPhonetic: {value.phonetic}\n")
        project.extended_attributes.append(definition)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
