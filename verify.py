"""Run the trusted A02 notebook locally with optional approval fields cleared."""
from pathlib import Path
import contextlib
import io
import json
import re
import tempfile

def load():
    source = Path(__file__).with_name("SafeRecovery.ipynb")
    cells = json.loads(source.read_text(encoding="utf8"))["cells"]
    namespace = {}
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        for index, cell in enumerate(cells, 1):
            if cell["cell_type"] != "code":
                continue
            code = "".join(cell["source"])
            # Saved form values must never count as approval during verification.
            code = re.sub(r'^(hold|restore)\s*=.*$', r'\1 = ""', code, flags=re.M)
            exec(compile(code, f"cell {index}", "exec"), namespace)
    if "15 checks passed" not in output.getvalue() or namespace["session"]["held"]:
        raise RuntimeError("Notebook verification failed")
    return namespace

@contextlib.contextmanager
def workspace():
    previous = tempfile.tempdir
    with tempfile.TemporaryDirectory(prefix="a02-check-") as root:
        tempfile.tempdir = root
        try:
            yield load()
        finally:
            tempfile.tempdir = previous

if __name__ == "__main__":
    with workspace() as app:
        print("15 notebook checks passed. Preview has no held files.")
