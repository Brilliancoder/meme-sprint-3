import os
import shutil
from pathlib import Path


def main():
    source = Path(__file__).resolve().with_name("entry.png")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    if source != destination.resolve():
        shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
