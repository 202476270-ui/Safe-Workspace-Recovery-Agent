"""Read-only what-if tool. Find the smallest effort budget meeting a target."""
import argparse
from verify import workspace

def recommend(rows, target):
    # For each effort level retain the largest total size and its filenames.
    levels = {0: (0, ())}
    for row in rows:
        if not row["eligible"]:
            continue
        for cost, (size, files) in list(levels.items()):
            effort = cost + row["effort"]
            total = size + row["KiB"]
            if effort <= 20 and total > levels.get(effort, (-1, ()))[0]:
                levels[effort] = (total, files + (row["file"],))
    for effort in sorted(levels):
        size, files = levels[effort]
        if size >= target:
            return effort, size, files
    return None

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=int, help="Target in whole KiB")
    args = parser.parse_args()
    if args.target < 0:
        parser.error("Target must be nonnegative")
    with workspace() as app:
        result = recommend(app["scan"](app["session"]), args.target)
        if result is None:
            print("No feasible plan within 20 effort points.")
        else:
            effort, size, files = result
            print("Minimum effort", effort, "| Potential KiB", size, "| Files", list(files))
        print("Preview only. Physical space freed: 0 KiB.")
