import os
import shutil
from pathlib import Path

source = Path(__file__).with_name("entry.png")
output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output.mkdir(parents=True, exist_ok=True)
shutil.copyfile(source, output / "entry.png")
