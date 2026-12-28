# Cat sofa image entry: copy the bundled picture out.
import os
import shutil

os.makedirs("/output", exist_ok=True)
shutil.copyfile(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg"),
    "/output/entry.png",
)
