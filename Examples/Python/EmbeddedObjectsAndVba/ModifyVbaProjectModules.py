"""Add and remove VBA modules without executing macros.

Source: Examples/CSharp/ExVbaProject.cs, ModifyVbaProjectModules.
"""
from pathlib import Path
from aspose.tasks import Project, VbaModule, OperationNotSupportedError
from aspose.tasks.saving import MPPSaveOptions


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:ModifyVbaProjectModules
        project = Project(data_dir / "VbaProject.mpp")
        module = VbaModule.create_procedural_module("Module20")
        module.source_code = '''Sub TestMacro()
        #If conUnicode Then
        Dim p As Project
        Set p = Application.ActiveProject
        MsgBox "This is a message from a new macro. Current project: " & p.Name
        #End If
        End Sub

        Private Sub Project_BeforePrint(ByVal pj As Project)

        End Sub'''
        project.vba_project.modules.append(module)
        project.vba_project.modules.remove(project.vba_project.modules["EventCode"])
        options = MPPSaveOptions()
        options.write_vba = True
        project.save(output_dir / "VbaProject.AddedModule.mpp", options)
        # ExEnd:ModifyVbaProjectModules
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
