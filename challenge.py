"""Separate synthetic challenge set. Labels describe the intended use of each file."""
from pathlib import Path
from verify import workspace

# The first two generated files have conventional names. The other two
# require recognizing a nested folder or an alternative object suffix.
samples = {
    "cache/avatar.cache": True, "build/widget.o": True,
    "cache/icons/avatar.tmp": True, "build/widget.obj": True,
    "notes/scratch.tmp": False, "logs/live.log": False,
    "backup/photos.cache": False, "src/tool.py": False,
}

def evaluate(app):
    demo = app["newDemo"]()
    for name in samples:
        app["addSample"](demo, name, 64)
    truth = {n for n, generated in samples.items() if generated}
    baseline = {n for n in samples if Path(n).suffix in {".cache", ".tmp", ".log", ".o"}}
    agent = {r["file"] for r in app["scan"](demo) if r["eligible"]}
    for label, picks in [("Extension only", baseline), ("Agent rules", agent)]:
        print(label, "correct", len(samples) - len(picks ^ truth), "/", len(samples))
        print("False positives", sorted(picks - truth))
        print("Missed candidates", sorted(truth - picks))
    demo["db"].close()

if __name__ == "__main__":
    with workspace() as app:
        evaluate(app)
