"""Create and read task custom fields and lookup values.

Source: Examples/CSharp/ExTask.cs, ReadWriteTaskExtendedAttributes.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, OperationNotSupportedError, Project, TimeUnitType, Value
from aspose.tasks.util import ChildTasksCollector, TaskUtils
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:ReadWriteTaskExtendedAttributes
        project = Project(data_dir / "ReadTaskExtendedAttributes.mpp")
        definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.START, ExtendedAttributeTask.START7, "Start 7")
        project.extended_attributes.append(definition)
        task = project.root_task.children.get_by_id(1)
        attribute = definition.create_extended_attribute()
        attribute.date_value = datetime.now()
        task.extended_attributes.append(attribute)

        definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.TEXT, ExtendedAttributeTask.TEXT1, "Task City Name")
        project.extended_attributes.append(definition)
        task = project.root_task.children.add("Task 1")
        attribute = definition.create_extended_attribute()
        attribute.text_value = "London"
        task.extended_attributes.append(attribute)

        definition = ExtendedAttributeDefinition.create_lookup_task_definition(CustomFieldType.TEXT, ExtendedAttributeTask.TEXT2, "Task Towns Name")
        for uid, town in ((1, "Town1"), (2, "Town2")):
            value = Value()
            value.id = uid
            value.string_value = town
            value.description = f"This is {town}"
            definition.add_lookup_value(value)
        project.extended_attributes.append(definition)
        task = project.root_task.children.add("Task 2")
        task.extended_attributes.append(definition.create_extended_attribute(definition.value_list[1]))

        definition = ExtendedAttributeDefinition.create_lookup_task_definition(CustomFieldType.DURATION, ExtendedAttributeTask.DURATION2, "Some duration")
        for uid, amount, unit, description in (
            (3, 4, TimeUnitType.HOUR, "4 hours"),
            (4, 1, TimeUnitType.DAY, "1 day"),
            (5, 1, TimeUnitType.HOUR, "1 hour"),
            (6, 10, TimeUnitType.DAY, "10 days"),
        ):
            value = Value()
            value.id = uid
            value.duration = project.get_duration(amount, unit)
            value.description = description
            definition.add_lookup_value(value)
        project.extended_attributes.append(definition)
        task = project.root_task.children.add("Task 3")
        task.extended_attributes.append(definition.create_extended_attribute(definition.value_list[3]))

        definition = ExtendedAttributeDefinition.create_lookup_task_definition(CustomFieldType.FINISH, ExtendedAttributeTask.FINISH2, "Some finish")
        for uid, date, description in (
            (7, datetime(1984, 1, 1, 0, 0, 1), "This is Value2"),
            (8, datetime(1994, 1, 1, 0, 1, 1), "This is Value3"),
            (9, datetime(2009, 12, 31), "This is Value4"),
            (10, datetime.now(), "This is Value6"),
        ):
            value = Value()
            value.id = uid
            value.date_time_value = date
            value.description = description
            definition.add_lookup_value(value)
        project.extended_attributes.append(definition)
        task = project.root_task.children.add("Task 4")
        task.extended_attributes.append(definition.create_extended_attribute(definition.value_list[3]))

        collector = ChildTasksCollector()
        TaskUtils.apply(project.root_task, collector, 0)
        for task in collector.tasks:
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
        project.save(output_dir / "ReadWriteTaskExtendedAttributes_out.mpp", SaveFileFormat.MPP)
        # ExEnd:ReadWriteTaskExtendedAttributes
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
