"""Create text, duration and finish custom fields.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, AddTaskExtendedAttributes.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, OperationNotSupportedError, Project, TimeUnitType, Value
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:AddTaskExtendedAttributes
        project = Project(data_dir / "Blank2010.mpp")
        definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.TEXT, ExtendedAttributeTask.TEXT1, "Task City Name")
        project.extended_attributes.append(definition)
        task = project.root_task.children.add("Task 1")
        attribute = definition.create_extended_attribute()
        attribute.text_value = "London"
        task.extended_attributes.append(attribute)
        project.save(output_dir / "PlainTextExtendedAttribute_out.mpp", SaveFileFormat.MPP)

        for kind, field, alias, name, prop, items, filename in (
            (CustomFieldType.TEXT, ExtendedAttributeTask.TEXT2, "Task Towns Name", "Task 2", "string_value",
             [(1, "Town1", "This is Town1"), (2, "Town2", "This is Town2")], "TextExtendedAttributeWithLookup_out.mpp"),
            (CustomFieldType.DURATION, ExtendedAttributeTask.DURATION2, "Some duration", "Task 3", "duration",
             [(2, (4, TimeUnitType.HOUR), "4 hours"), (3, (1, TimeUnitType.DAY), "1 day"),
              (4, (1, TimeUnitType.HOUR), "1 hour"), (7, (10, TimeUnitType.DAY), "10 days")], "DurationExtendedAttributeWithLookup_out.mpp"),
            (CustomFieldType.FINISH, ExtendedAttributeTask.FINISH2, "Some finish", "Task 4", "date_time_value",
             [(2, datetime(1984, 1, 1, 0, 0, 1), "This is Value2"), (3, datetime(1994, 1, 1, 0, 1, 1), "This is Value3"),
              (4, datetime(2009, 12, 31), "This is Value4"), (7, datetime.now(), "This is Value6")], "FinishExtendedAttributeWithLookup_out.mpp"),
        ):
            project = Project(data_dir / "Blank2010.mpp")
            definition = ExtendedAttributeDefinition.create_lookup_task_definition(kind, field, alias)
            for uid, val, description in items:
                value = Value()
                value.id = uid
                setattr(value, prop, project.get_duration(*val) if prop == "duration" else val)
                value.description = description
                definition.add_lookup_value(value)
            project.extended_attributes.append(definition)
            task = project.root_task.children.add(name)
            task.extended_attributes.append(definition.create_extended_attribute(definition.value_list[len(items) - 1]))
            project.save(output_dir / filename, SaveFileFormat.MPP)
        # ExEnd:AddTaskExtendedAttributes
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
