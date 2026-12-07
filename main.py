import os

ENTRY = """The typo sat in a file whose README says DO NOT EDIT, so 46 tabs went to finding who wrote the README, and the 47th is their out-of-office reply."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Guard: make sure the output directory exists and is writable.
    # On any OS error, fall back to the current working directory.
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe_path = os.path.join(out_dir, ".write-probe")
        with open(probe_path, "w", encoding="utf-8") as probe_file:
            probe_file.write("ok")
        os.remove(probe_path)
    except OSError:
        out_dir = os.getcwd()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
