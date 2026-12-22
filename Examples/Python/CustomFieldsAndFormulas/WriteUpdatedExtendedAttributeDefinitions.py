"""Save updated task and resource custom field definitions.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, WriteUpdatedExtendedAttributeDefinitions.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import ElementType, ExtendedAttributeDefinition, ExtendedAttributeResource, ExtendedAttributeTask, OperationNotSupportedError, Project, TimeUnitType, Value
from aspose.tasks.saving import MPPSaveOptions


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:WriteUpdatedExtendedAttributeDefinitions
        project = Project(data_dir / "WriteUpdatedExtendedAttributeDefinitions.mpp")

        def lookup(field, alias, items, resource=False):
            factory = (ExtendedAttributeDefinition.create_lookup_resource_definition
                       if resource else ExtendedAttributeDefinition.create_lookup_task_definition)
            definition = factory(field, alias)
            if not resource and field == ExtendedAttributeTask.TEXT3:
                definition.element_type = ElementType.TASK
            project.extended_attributes.append(definition)
            for uid, prop, value, description in items:
                item = Value()
                item.id = uid
                setattr(item, prop, value)
                item.description = description
                definition.add_lookup_value(item)
            return definition

        lookup(ExtendedAttributeTask.TEXT3, "New text3 attribute", [
            (1, "val", "Text value1", "Text value descr"),
        ])
        cost = lookup(ExtendedAttributeTask.COST1, "New cost1 attribute", [
            (2, "val", "99900", "Cost value 1 descr"),
            (3, "val", "11100", "Cost value 2 descr"),
        ])
        task = project.root_task.children.add("New task")
        task.extended_attributes.append(cost.create_extended_attribute(cost.value_list[0]))
        lookup(ExtendedAttributeTask.START7, "New start 7 attribute", [
            (4, "date_time_value", datetime.now(), "Start 7 value description"),
        ])
        lookup(ExtendedAttributeTask.FINISH4, "New finish 4 attribute", [
            (5, "date_time_value", datetime.now(), "Finish 4 value description"),
        ])
        lookup(ExtendedAttributeTask.NUMBER20, "New number attribute", [
            (6, "val", "1", "Number 1 value"),
            (7, "val", "2", "Number 2 value"),
            (8, "val", "3", "Number 3 value"),
        ])
        lookup(ExtendedAttributeResource.START5, "New start5 attribute", [
            (9, "date_time_value", datetime.now(), "this is start5 value descr"),
        ], resource=True)
        duration = ExtendedAttributeDefinition.create_task_definition(ExtendedAttributeTask.DURATION1, "New Duration")
        project.extended_attributes.append(duration)
        task = project.root_task.children.add("New task")
        attribute = duration.create_extended_attribute()
        attribute.duration_value = project.get_duration(3.0, TimeUnitType.HOUR)
        task.extended_attributes.append(attribute)
        options = MPPSaveOptions()
        options.write_view_data = True
        project.save(output_dir / "WriteUpdatedExtendedAttributeDefinitions_out.mpp", options)
        # ExEnd:WriteUpdatedExtendedAttributeDefinitions
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
