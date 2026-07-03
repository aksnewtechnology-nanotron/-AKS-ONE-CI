# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import PyInstaller.__main__
import os
import sys

def build():
    # Define paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    main_script = os.path.join(base_dir, "main.py")
    icon_path = os.path.join(base_dir, "assets", "icons", "icon.ico")

    # Collect data files
    # Format: "source;destination" (Windows) or "source:destination" (Unix)
    sep = ";" if sys.platform == "win32" else ":"

    add_data = [
        f"assets{sep}assets",
        f"ui{sep}ui",
        f"modules{sep}modules",
        f"adb{sep}adb",
        f"config.py{sep}."
    ]

    args = [
        main_script,
        "--onefile",
        "--windowed",
        f"--icon={icon_path}",
        f"--name=AKS_NEWS_TECHNOLOGY_ULTIMATE_BOX_KIT",
    ]

    for data in add_data:
        args.append(f"--add-data={data}")

    print(f"Starting build with args: {' '.join(args)}")
    PyInstaller.__main__.run(args)

if __name__ == "__main__":
    build()
