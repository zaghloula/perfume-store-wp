#!/usr/bin/env python3
"""Build playground/blueprint.json from the theme and the seed script.

The blueprint is a self-contained recipe for WordPress Playground: it installs
Astra and WooCommerce, writes this child theme, activates it, and imports the
demo content. Nothing is fetched from GitHub at run time, so the blueprint
works from a raw file URL as well as from the Playground site.

Usage:
    python3 tools/build-blueprint.py
    python3 tools/build-blueprint.py --url     # also print the Playground link
"""

import json
import pathlib
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
THEME = ROOT / "astra-child"
SEED = ROOT / "seed" / "seed-content.php"
OUT = ROOT / "playground" / "blueprint.json"
RAW = "https://raw.githubusercontent.com/zaghloula/perfume-store-wp/main/playground/blueprint.json"


def main() -> int:
    css = (THEME / "style.css").read_text(encoding="utf-8")
    functions = (THEME / "functions.php").read_text(encoding="utf-8")
    motion = (THEME / "assets" / "dar-abeer.js").read_text(encoding="utf-8")
    seed = SEED.read_text(encoding="utf-8")

    blueprint = {
        "$schema": "https://playground.wordpress.net/blueprint-schema.json",
        "landingPage": "/",
        "preferredVersions": {"php": "8.1", "wp": "latest"},
        "steps": [
            {"step": "login", "username": "admin", "password": "password"},
            {"step": "setSiteLanguage", "language": "ar"},
            {
                "step": "installTheme",
                "themeData": {"resource": "wordpress.org/themes", "slug": "astra"},
                "options": {"activate": True},
            },
            {
                "step": "installPlugin",
                "pluginData": {"resource": "wordpress.org/plugins", "slug": "woocommerce"},
                "options": {"activate": True},
            },
            {"step": "mkdir", "path": "/wordpress/wp-content/themes/astra-child"},
            {"step": "mkdir", "path": "/wordpress/wp-content/themes/astra-child/assets"},
            {
                "step": "writeFile",
                "path": "/wordpress/wp-content/themes/astra-child/style.css",
                "data": css,
            },
            {
                "step": "writeFile",
                "path": "/wordpress/wp-content/themes/astra-child/functions.php",
                "data": functions,
            },
            {
                "step": "writeFile",
                "path": "/wordpress/wp-content/themes/astra-child/assets/dar-abeer.js",
                "data": motion,
            },
            {"step": "writeFile", "path": "/wordpress/seed-content.php", "data": seed},
            # Activate the child theme and import the demo content in one PHP step.
            # (The blueprint "wp-cli" step downloads wp-cli.phar at run time and can
            # fail on a slow connection, so this path avoids it entirely.)
            {
                "step": "runPHP",
                "code": (
                    "<?php require_once '/wordpress/wp-load.php';"
                    "switch_theme('astra-child');"
                    "require '/wordpress/seed-content.php';"
                ),
            },
        ],
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(blueprint, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size} bytes)")

    if "--url" in sys.argv:
        print("https://playground.wordpress.net/?blueprint-url=" + urllib.parse.quote(RAW, safe=""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
