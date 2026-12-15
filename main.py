import os


def excuse():
    route = ["my ex's house", "my old school", "a parade I'm now apparently part of"]
    return "Sorry I'm late — my GPS routed me past " + ", ".join(route[:2]) + ", and " + route[2] + "."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    line = excuse()
    assert 1 <= len(line) <= 200
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
