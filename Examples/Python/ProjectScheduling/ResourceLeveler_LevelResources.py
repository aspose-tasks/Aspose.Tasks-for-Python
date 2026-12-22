"""Level a selected resource with progress messages.

Source: Examples/CSharp/ExResourceLeveling.cs, ResourceLeveler_LevelResources.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import MessageLevel, Project, OperationNotSupportedError
from aspose.tasks.leveling import LevelingOptions, ResourceLeveler


class LevelingMessageHandler:
    def message(self, level, message):
        print(f"[{level}] : {message}")


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Software Development Plan.mpp")
    options = LevelingOptions()
    options.start_date = datetime(2013, 3, 10)
    options.finish_date = datetime(2013, 4, 30)
    options.resources = [project.resources.get_by_id(7)]
    options.message_level = MessageLevel.INFORMATION
    options.message_handler = LevelingMessageHandler()
    try:
        ResourceLeveler.level_resources(project, options)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
