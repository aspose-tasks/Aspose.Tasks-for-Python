"""Save a project template without actual and baseline values.

Source: Examples/CSharp/ExProject.cs, SaveProjectDataAsTemplate.
"""
from pathlib import Path
from aspose.tasks import Project, FileFormat, OperationNotSupportedError
from aspose.tasks.saving import SaveTemplateOptions


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:SaveProjectDataAsTemplate
        project = Project(data_dir / "Project2.mpp")
        info = Project.get_project_file_info(data_dir / "Project2.mpp")
        if info.project_file_format == FileFormat.MPP14:
            print("Project file format is ok")
        options = SaveTemplateOptions()
        options.remove_actual_values = True
        options.remove_baseline_values = True
        destination = output_dir / "SaveProjectDataAsTemplate_out.mpt"
        project.save_as_template(destination, options)
        info = Project.get_project_file_info(destination)
        if info.project_file_format == FileFormat.MPT14:
            print("Template FileFormat is ok")
        # ExEnd:SaveProjectDataAsTemplate
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
