[![PyPI](https://img.shields.io/pypi/v/aspose-tasks)](https://pypi.org/project/aspose-tasks/) [![PyPI downloads](https://img.shields.io/pypi/dm/aspose-tasks)](https://pypi.org/project/aspose-tasks/) ![GitHub](https://img.shields.io/github/license/aspose-tasks/Aspose.Tasks-for-Python)

# Python API to Manipulate Project Files

[Aspose.Tasks for Python via .NET](https://products.aspose.com/tasks/python-net/) is a Python library that helps developers create, edit, render and convert project files without requiring Microsoft Project®.

Aspose.Tasks for Python via .NET is an on-premises API for working with projects, formulas, calendars, calendar exceptions, tasks, task links, task baselines, project resources, resource assignments, currencies, exception handling, reporting and project risk analysis (Monte Carlo simulation).

This repository contains independent, runnable Python examples organized by functional topic, together with sample project files.

<p align="center">
  <a title="Download complete Aspose.Tasks for Python examples" href="https://github.com/aspose-tasks/Aspose.Tasks-for-Python/archive/refs/heads/master.zip">
    <img alt="Download examples" src="https://raw.githubusercontent.com/AsposeExamples/java-examples-dashboard/master/images/downloadZip-Button-Large.png" />
  </a>
</p>

| Directory | Description |
| --- | --- |
| [Examples](https://github.com/aspose-tasks/Aspose.Tasks-for-Python/tree/master/Examples) | Python examples and instructions for running them. |
| [Examples/Python](https://github.com/aspose-tasks/Aspose.Tasks-for-Python/tree/master/Examples/Python) | Browse examples by topic. |
| [Examples/Data](https://github.com/aspose-tasks/Aspose.Tasks-for-Python/tree/master/Examples/Data) | Sample input project files used by the examples. |

## Project File Processing via Python

- Set project scheduling options, start dates and finish dates.
- Modify project rates, task types and fixed cost accrual settings.
- Manage project extended attributes, custom fields and formulas.
- Define project calendars, weekdays, working times and calendar exceptions.
- Work with task baselines, durations and constraints.
- Apply links among tasks and create milestones, estimated, critical and effort-driven tasks.
- Manage resource costs, rates, work and variances.
- Work with resource assignments, costs and budgets.
- Import and export Microsoft Project and Primavera files.
- Customize project views, Gantt charts and timescales.
- Generate project reports and perform project risk analysis.

## Read Project Formats

**Microsoft Project:** MPP, MPT, MPX, XML

**Primavera:** P6 XML, XER

## Save Projects As

**Microsoft Project:** MPP, MPX, XML

**Primavera:** P6 XML, XER

**Microsoft Office:** XLSX

**Fixed Layout:** PDF, XPS

**Images:** JPEG, PNG, BMP, GIF, TIFF, SVG

**Text:** CSV, TXT

**Others:** HTML, XAML

See the [documentation](https://docs.aspose.com/tasks/python-net/) for format-specific options and limitations.

## Platform Independence

Aspose.Tasks for Python via .NET 26.12 supports CPython 3.7 through 3.15 on platforms for which wheels are available. These include Windows (x86 and x64), Linux (x64 and ARM64) and macOS (Intel and Apple Silicon).

The wheel bundles a private .NET runtime; a separately installed .NET runtime is not required. Linux wheels require glibc 2.28 or later, GCC/C++ runtime libraries and OpenSSL 1.1.1 or later. macOS wheels require macOS 12 or later.

## Get Started with Aspose.Tasks for Python

Install version 26.12.0 or a compatible later version of the package:

```bash
python -m pip install "aspose-tasks>=26.12.0"
```

To upgrade an existing installation, run `python -m pip install --upgrade aspose-tasks`.

## Run the Examples

Clone or download the [official examples repository](https://github.com/aspose-tasks/Aspose.Tasks-for-Python), then run the examples from its root directory:

```bash
python Examples/run_examples.py
```

To run an individual example:

```bash
python Examples/Python/Tasks/CreateNewTask.py
```

The examples use the Python API introduced in 26.12, including indexer-based field access, standard Python dates, paths and collections. See the [example topic index](https://github.com/aspose-tasks/Aspose.Tasks-for-Python/blob/master/Examples/README.md#example-topics) and [running instructions](https://github.com/aspose-tasks/Aspose.Tasks-for-Python/blob/master/Examples/README.md) for details.

Some operations, including saving MPP files, require a valid license. See the [licensing documentation](https://docs.aspose.com/tasks/python-net/licensing/) or request a [temporary license](https://purchase.aspose.com/temporary-license).

## Convert a Microsoft Project MPP File to PDF

```python
from aspose.tasks import Project
from aspose.tasks.saving import SaveFileFormat

project = Project("template.mpp")
project.save("output.pdf", SaveFileFormat.PDF)
```

## Create a Project from Scratch

```python
from aspose.tasks import Project
from aspose.tasks.saving import SaveFileFormat

project = Project()
task = project.root_task.children.add("Summary1")
task.children.add("Subtask1")

project.save("output.xml", SaveFileFormat.XML)
```

---

##### [Demos](https://products.aspose.app/tasks/family):

- [Conversion](https://products.aspose.app/tasks/conversion)
- [Viewer](https://products.aspose.app/tasks/viewer)
- [Metadata](https://products.aspose.app/tasks/metadata)
- [Downloader](https://products.aspose.app/tasks/downloader)

---

[Home](https://www.aspose.com/) | [Product Page](https://products.aspose.com/tasks/python-net/) | [Docs](https://docs.aspose.com/tasks/python-net/) | [Demos](https://products.aspose.app/tasks/family) | [API Reference](https://reference.aspose.com/tasks/python-net/) | [Examples](https://github.com/aspose-tasks/Aspose.Tasks-for-Python) | [Blog](https://blog.aspose.com/categories/aspose.tasks-product-family/) | [Search](https://search.aspose.com/) | [Free Support](https://forum.aspose.com/c/tasks) | [Temporary License](https://purchase.aspose.com/temporary-license)
