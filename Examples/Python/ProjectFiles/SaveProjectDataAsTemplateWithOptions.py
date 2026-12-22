"""Save a project template without costs, actuals, rates and baselines.

Source: Examples/CSharp/SavingOptions/ExSaveTemplateOptions.cs, SaveProjectDataAsTemplate.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import SaveTemplateOptions
from aspose.tasks import OperationNotSupportedError


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:SaveProjectDataAsTemplate
    try:
        data_dir = Path(__file__).resolve().parents[2] / "Data"
        project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
        info = Project.get_project_file_info(data_dir / "EstimatedMilestoneTasks.mpp")
        print(f"Project File Format: {info.project_file_format}")
        options = SaveTemplateOptions()
        options.remove_fixed_costs = True
        options.remove_actual_values = True
        options.remove_resource_rates = True
        options.remove_baseline_values = True
        path = output_dir / "SaveProjectDataAsTemplate_out.mpt"
        project.save_as_template(path, options)
        info = Project.get_project_file_info(path)
        print(f"Project File Format: {info.project_file_format}")
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd:SaveProjectDataAsTemplate


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
