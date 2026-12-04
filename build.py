#!/usr/bin/env python3
"""Static site builder.

content/*.json + templates/ + src/  ->  public/

Usage:  python3 build.py
Fails (exit code 1) if any language misses a key that exists in en.json.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

try:
    from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
except ImportError:  # pragma: no cover
    sys.exit("ERROR: Jinja2 is not installed. Run: pip install jinja2")

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
TEMPLATES = ROOT / "templates"
SRC = ROOT / "src"
PUBLIC = ROOT / "public"
REFERENCE_LANG = "en"


class BuildError(Exception):
    pass


# ---------------------------------------------------------------- content
def load_json(path: Path) -> dict:
    try:
        with path.open(encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        raise BuildError(f"missing file: {path.relative_to(ROOT)}")
    except json.JSONDecodeError as exc:
        raise BuildError(f"invalid JSON in {path.relative_to(ROOT)}: {exc}")


def load_content() -> tuple[dict, dict[str, dict]]:
    site = load_json(CONTENT / "site.json")
    langs = {lang["code"]: load_json(CONTENT / f"{lang['code']}.json") for lang in site["languages"]}
    if REFERENCE_LANG not in langs:
        raise BuildError(f"reference language '{REFERENCE_LANG}' is not listed in site.json")
    return site, langs


def compare(ref, other, path: str, errors: list[str], warnings: list[str]) -> None:
    """Recursively check that `other` has the same structure as `ref`."""
    if isinstance(ref, dict):
        if not isinstance(other, dict):
            errors.append(f"{path or '<root>'}: expected an object")
            return
        for key, value in ref.items():
            sub = f"{path}.{key}" if path else key
            if key not in other:
                errors.append(f"missing key '{sub}'")
            else:
                compare(value, other[key], sub, errors, warnings)
        for key in other:
            if key not in ref:
                warnings.append(f"extra key '{path + '.' if path else ''}{key}' (not in {REFERENCE_LANG}.json)")
    elif isinstance(ref, list):
        if not isinstance(other, list):
            errors.append(f"{path}: expected a list")
            return
        if len(ref) != len(other):
            errors.append(f"{path}: list has {len(other)} items, {REFERENCE_LANG}.json has {len(ref)}")
        for i, (a, b) in enumerate(zip(ref, other)):
            compare(a, b, f"{path}[{i}]", errors, warnings)
    elif isinstance(ref, str):
        if not isinstance(other, str):
            errors.append(f"{path}: expected text")
        elif ref.strip() and not other.strip():
            errors.append(f"{path}: empty translation")


def check_keys(langs: dict[str, dict]) -> None:
    ref = langs[REFERENCE_LANG]
    problems = []
    for code, data in langs.items():
        if code == REFERENCE_LANG:
            continue
        errors: list[str] = []
        warnings: list[str] = []
        compare(ref, data, "", errors, warnings)
        for w in warnings:
            print(f"  warning [{code}.json] {w}")
        problems += [f"[{code}.json] {e}" for e in errors]
    if problems:
        raise BuildError("translation check failed:\n  " + "\n  ".join(problems))


# ---------------------------------------------------------------- assets
def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:10]


def copy_assets() -> dict[str, str]:
    """Copy src/ to public/ and return {asset path: version hash} for cache busting."""
    versions = {}
    for item in SRC.rglob("*"):
        if item.is_dir():
            continue
        rel = item.relative_to(SRC)
        dest = PUBLIC / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(item, dest)
        if rel.parts[0] == "assets":
            versions[rel.relative_to("assets").as_posix()] = file_hash(item)
    return versions


# ---------------------------------------------------------------- render
def make_env(versions: dict[str, str]) -> Environment:
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES)),
        autoescape=select_autoescape(["html"]),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
    )

    def asset(path: str, prefix: str) -> str:
        if path not in versions:
            raise BuildError(f"template references unknown asset: {path}")
        return f"{prefix}assets/{path}?v={versions[path]}"

    env.globals["asset"] = asset
    return env


def page_url(site: dict, code: str, file: str, prefix: str) -> str:
    base = site.get("base_url", "").rstrip("/")
    return f"{base}/{code}/{file}" if base else f"{prefix}{code}/{file}"


def root_url(site: dict, prefix: str) -> str:
    base = site.get("base_url", "").rstrip("/")
    return f"{base}/" if base else f"{prefix}index.html"


def render(env: Environment, template: str, out: Path, **ctx) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    html = env.get_template(template).render(**ctx)
    out.write_text(html, encoding="utf-8")


def build() -> None:
    site, langs = load_content()
    print(f"Loaded languages: {', '.join(langs)}")
    check_keys(langs)
    print("Translation keys: OK")

    if PUBLIC.exists():
        shutil.rmtree(PUBLIC)
    PUBLIC.mkdir()
    versions = copy_assets()
    env = make_env(versions)

    count = 0
    for lang in site["languages"]:
        code = lang["code"]
        t = langs[code]
        for page in site["pages"]:
            alternates = [
                {"code": l["code"], "href": page_url(site, l["code"], page["file"], "../")}
                for l in site["languages"]
            ]
            render(
                env,
                page["template"],
                PUBLIC / code / page["file"],
                site=site,
                lang=lang,
                t=t,
                p=t["pages"][page["slug"]],
                page=page,
                prefix="../",
                alternates=alternates,
                x_default=root_url(site, "../"),
            )
            count += 1

    # Root language chooser and the three-language 404 page.
    render(env, "root.html", PUBLIC / "index.html", site=site, langs=langs, prefix="")
    # 404 is served at arbitrary URLs by Apache, so it uses root-absolute paths.
    render(env, "404.html", PUBLIC / "404.html", site=site, langs=langs, prefix="/")
    count += 2
    print(f"Rendered {count} HTML files into {PUBLIC.relative_to(ROOT)}/")


if __name__ == "__main__":
    try:
        build()
    except BuildError as exc:
        print(f"BUILD FAILED: {exc}", file=sys.stderr)
        sys.exit(1)
    except Exception as exc:  # template errors (e.g. undefined variable)
        print(f"BUILD FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        sys.exit(1)
