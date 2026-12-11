"""Automated verification tests for Practical-01 through Practical-10 notebooks."""

import asyncio
import copy
import os
import subprocess
import sys
import warnings
from pathlib import Path

import nbformat
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

EXPECTED_NOTEBOOKS = [
    REPO_ROOT / "Practical-01-Python-ML-Packages" / "executable" / "Practical_1_Executable.ipynb",
    REPO_ROOT / "Practical-02-Covariance-and-Correlation" / "executable" / "Practical_2_Executable.ipynb",
    REPO_ROOT / "Practical-03-Linear-Regression-Residuals" / "executable" / "Practical_3_Executable.ipynb",
    REPO_ROOT / "Practical-04-Distance-Measures" / "executable" / "Practical_4_Executable.ipynb",
    REPO_ROOT / "Practical-05-Decision-Tree-ID3" / "executable" / "Practical_5_Executable.ipynb",
    REPO_ROOT / "Practical-06-KNN-Classification" / "executable" / "Practical_6_Executable.ipynb",
    REPO_ROOT / "Practical-07-PCA-Feature-Reduction" / "executable" / "Practical_7_Executable.ipynb",
    REPO_ROOT / "Practical-08-Naive-Bayes-Text-Classification" / "executable" / "Practical_8_Executable.ipynb",
    REPO_ROOT / "Practical-09-SVM-Hyperparameter-Tuning" / "executable" / "Practical_9_Executable.ipynb",
    REPO_ROOT / "Practical-10-Perceptron-Learning" / "executable" / "Practical_10_Executable.ipynb",
]


def _configure_windows_event_loop() -> None:
    """Use the selector event loop policy on Windows for ZeroMQ compatibility."""
    if sys.platform.startswith("win"):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", DeprecationWarning)
            asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())


def test_all_ten_executable_notebooks_exist() -> None:
    """Ensure all 10 expected executable notebooks exist on disk."""
    missing = [str(path.relative_to(REPO_ROOT)) for path in EXPECTED_NOTEBOOKS if not path.is_file()]
    assert not missing, f"Missing executable notebooks: {missing}"


@pytest.mark.parametrize(
    "notebook_path",
    EXPECTED_NOTEBOOKS,
    ids=[p.stem for p in EXPECTED_NOTEBOOKS],
)
def test_notebook_structure_and_saved_outputs(notebook_path: Path) -> None:
    """Validate structure, documentation sections, saved outputs, and zero errors."""
    nb = nbformat.read(notebook_path, as_version=4)
    assert nb.nbformat >= 4
    assert nb.cells, f"{notebook_path.name} has no cells"

    markdown_text = "\n".join(
        cell.source for cell in nb.cells if cell.cell_type == "markdown"
    ).lower()
    assert "aim" in markdown_text, f"{notebook_path.name} missing Aim section"
    assert "conclusion" in markdown_text, f"{notebook_path.name} missing Conclusion section"

    code_cells = [cell for cell in nb.cells if cell.cell_type == "code"]
    assert code_cells, f"{notebook_path.name} has no code cells"

    total_outputs = 0
    plot_outputs = 0
    for idx, cell in enumerate(code_cells):
        assert cell.source.strip(), f"{notebook_path.name} has empty code cell at index {idx}"
        assert cell.execution_count is not None, (
            f"{notebook_path.name} code cell {idx} has no execution_count"
        )
        for output in cell.get("outputs", []):
            total_outputs += 1
            assert output.get("output_type") != "error", (
                f"{notebook_path.name} code cell {idx} contains error output: "
                f"{output.get('ename')}: {output.get('evalue')}"
            )
            data = output.get("data", {})
            if "image/png" in data:
                plot_outputs += 1

    assert total_outputs > 0, f"{notebook_path.name} has no saved cell outputs"
    assert plot_outputs > 0, f"{notebook_path.name} has no saved image/png plots"


@pytest.mark.skipif(
    os.environ.get("EXECUTE_NOTEBOOKS") != "1",
    reason="Set EXECUTE_NOTEBOOKS=1 to run full end-to-end kernel execution",
)
@pytest.mark.parametrize(
    "notebook_path",
    EXPECTED_NOTEBOOKS,
    ids=[p.stem for p in EXPECTED_NOTEBOOKS],
)
def test_notebook_executes_cleanly(notebook_path: Path) -> None:
    """Execute each notebook in-memory via nbclient and verify zero errors."""
    from nbclient import NotebookClient

    _configure_windows_event_loop()
    nb = nbformat.read(notebook_path, as_version=4)
    nb_copy = copy.deepcopy(nb)

    client = NotebookClient(
        nb_copy,
        timeout=120,
        kernel_name="python3",
        resources={"metadata": {"path": str(notebook_path.parent)}},
    )
    client.execute(stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    for idx, cell in enumerate(nb_copy.cells):
        if cell.cell_type != "code":
            continue
        for output in cell.get("outputs", []):
            assert output.get("output_type") != "error", (
                f"Execution error in {notebook_path.name} cell {idx}: "
                f"{output.get('ename')}: {output.get('evalue')}"
            )
