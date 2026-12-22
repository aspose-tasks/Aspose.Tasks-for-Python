"""Modify and copy definition collections.

Source: Examples/CSharp/ExExtendedAttributeDefinitionCollection.cs, WorkWithExtendedAttributeDefinitionCollection.
"""
from pathlib import Path
from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, ExtendedAttributeResource, Prj


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "ReadTaskExtendedAttributes.mpp")
    definitions = project.extended_attributes
    definitions.clear()
    task_definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.START, ExtendedAttributeTask.START7, "Start 7")
    definitions.append(task_definition)
    print(f"Iterate over extended attributes of {definitions.parent_project[Prj.NAME]} project:")
    for definition in definitions:
        print(f"Attribute Alias: {definition.alias}\nAttribute CfType: {definition.cf_type}\n")
    resource_definition = ExtendedAttributeDefinition.create_resource_definition(CustomFieldType.COST, ExtendedAttributeResource.COST5, "My cost")
    if resource_definition not in definitions:
        definitions.append(resource_definition)
    resource_definition2 = ExtendedAttributeDefinition.create_resource_definition(CustomFieldType.COST, ExtendedAttributeResource.COST1, "My Cost 2")
    if resource_definition2 not in definitions:
        definitions.insert(0, resource_definition2)
    del definitions[0]
    assert len(definitions) == 2
    print(f"Count of project's extended attribute definitions: {len(definitions)}")
    for definition in definitions:
        print(f"Attribute Alias: {definition.alias}\nAttribute CfType: {definition.cf_type}")
    other = Project()
    other.extended_attributes.extend(list(definitions))
    for definition in other.extended_attributes:
        print(f"Attribute Alias: {definition.alias}\nAttribute CfType: {definition.cf_type}\n")
    for definition in list(definitions):
        definitions.remove(definition)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
