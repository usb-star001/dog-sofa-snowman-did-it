"""Entry for make.fun: Dog Pretending It Never Touched the Sofa Cushion.

Copies the bundled 1024x1024 image to /output/entry.png.
"""
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().with_name("entry.jpg")
    if not source.is_file():
        raise SystemExit(f"missing bundled image: {source}")
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output)
    print(f"wrote {output} ({output.stat().st_size} bytes) from {source.name}")


if __name__ == "__main__":
    main()
