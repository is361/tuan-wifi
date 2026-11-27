import os
open(os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt"), "w", encoding="utf-8").write("Diplomatic")
