"""Build the portable Vacay Vitals archive using only the Python standard library."""

import argparse
import io
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "vacay-vitals"
SOURCE = ROOT / "skills" / NAME
OUTPUT = ROOT / "dist" / (NAME + ".zip")


def build():
    """Include only reviewed, non-executable files under one top-level folder."""
    entries = {
        "SKILL.md": SOURCE / "SKILL.md",
        "agents/openai.yaml": SOURCE / "agents/openai.yaml",
        "references/sources.md": SOURCE / "references/sources.md",
        "assets/logo.png": SOURCE / "assets/logo.png",
        "LICENSE": ROOT / "LICENSE",
        "VERSION": ROOT / "VERSION",
    }
    buffer = io.BytesIO()
    with ZipFile(buffer, "w") as archive:
        for relative, path in entries.items():
            if path.is_symlink() or path.resolve() != path:
                raise ValueError(f"Refusing a symlink in {path}")
            # Fixed timestamp, file mode and uncompressed bytes for reproducible builds.
            info = ZipInfo(f"{NAME}/{relative}")
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())
    return buffer.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify without writing")
    args = parser.parse_args()
    data = build()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_bytes() != data:
            raise SystemExit("Archive missing or stale. Run python3 tools/build.py")
        print("Archive matches the sources.")
    else:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_bytes(data)
        print(f"Built {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
