"""Ship the rendered front page to the grader's output folder."""
# Reads entry.png from beside this script and writes it, byte for byte, to
# the directory MAKEFUN_OUTPUT_DIR names (default /output). The copy is
# verified with a SHA-256 digest so the two grader runs must agree.
from hashlib import sha256
from os import environ, makedirs
from pathlib import Path


def place_page() -> Path:
    here = Path(__file__).resolve().parent
    picture = here / "entry.png"
    if not picture.exists():
        raise FileNotFoundError(f"missing {picture}")
    out_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    makedirs(out_dir, exist_ok=True)
    target = out_dir / "entry.png"
    data = picture.read_bytes()
    target.write_bytes(data)
    if sha256(target.read_bytes()).hexdigest() != sha256(data).hexdigest():
        raise RuntimeError("output bytes differ from entry.png")
    return target


place_page()
