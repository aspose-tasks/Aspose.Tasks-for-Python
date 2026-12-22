"""Read VBA project metadata.

Source: Examples/CSharp/ExVbaProject.cs, ReadVbaProjectInformation.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadVbaProjectInformation
    project = Project(data_dir / "VbaProject.mpp")
    vba = project.vba_project
    print(f"VbaProject.Name {vba.name}")
    print(f"VbaProject.Description {vba.description}")
    print(f"VbaProject.CompilationArguments {vba.compilation_arguments}")
    print(f"VbaProject.HelpContextId {vba.help_context_id}")
    print(f"VbaProject.HelpFile {vba.help_file}")
    # ExEnd:ReadVbaProjectInformation


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
