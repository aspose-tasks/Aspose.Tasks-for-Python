"""Export Primavera XML without the root task.

Source: Examples/CSharp/SavingOptions/ExPrimaveraXmlSaveOptions.cs, ExportProjectDataToPrimaveraXML.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PrimaveraXmlSaveOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:ExportProjectDataToPrimaveraXML
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Project.xml")
    options = PrimaveraXmlSaveOptions()
    options.save_root_task = False
    project.save(output_dir / "UsingPrimaveraXMLSaveOptions_out.xml", options)
    # ExEnd:ExportProjectDataToPrimaveraXML


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
