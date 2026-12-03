"""Build checksummed release artifacts from a committed Git snapshot."""

import argparse
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path


def run(*command, cwd):
    subprocess.run(command, cwd=cwd, check=True)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument(
        "--javascript",
        action="store_true",
        help="Build kokoro.js when the selected repository contains it.",
    )
    parser.add_argument(
        "--website",
        action="store_true",
        help="Build and archive this repository's documentation website.",
    )
    parser.add_argument("--index-url", help="Optional build-dependency mirror")
    parser.add_argument(
        "--no-isolation",
        action="store_true",
        help="Build via python -m build --no-isolation instead of uv build.",
    )
    args = parser.parse_args()
    repo = args.repo.resolve(strict=True)
    output = args.output.resolve()
    if output.exists():
        raise FileExistsError(
            f"Refusing to reuse an existing release directory: {output}"
        )
    commit = subprocess.check_output(
        ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True
    ).strip()
    uv = None if args.no_isolation else shutil.which("uv")
    if not args.no_isolation and not uv:
        raise FileNotFoundError("uv is required (or pass --no-isolation)")
    if args.javascript and not (repo / "kokoro.js" / "package-lock.json").is_file():
        parser.error(
            "--javascript requires kokoro.js; use --website for the Kokoro-ONNX documentation."
        )
    if args.website and not (repo / "website" / "package-lock.json").is_file():
        parser.error(
            "--website requires website/package-lock.json in the selected repository."
        )
    source = repo

    def verify_source():
        current = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=repo, text=True
        ).strip()
        changes = subprocess.check_output(
            ["git", "status", "--porcelain", "--untracked-files=normal"],
            cwd=repo,
            text=True,
        )
        if current != commit or changes:
            raise RuntimeError(
                "Release builds require a clean checkout at the recorded commit: "
                + changes
            )

    verify_source()
    output.mkdir(parents=True)
    os.environ["SOURCE_DATE_EPOCH"] = subprocess.check_output(
        ["git", "show", "-s", "--format=%ct", commit], cwd=repo, text=True
    ).strip()
    manifest = tomllib.loads((source / "pyproject.toml").read_text(encoding="utf-8"))
    if args.no_isolation:
        run(
            sys.executable,
            "-m",
            "build",
            "--no-isolation",
            "--outdir",
            str(output),
            str(source),
            cwd=source,
        )
    else:
        command = [uv, "build", "--project", str(source), "--out-dir", str(output)]
        if args.index_url:
            command.extend(["--default-index", args.index_url])
        run(*command, cwd=source)
    if args.javascript:
        npm = shutil.which("npm.cmd" if os.name == "nt" else "npm")
        if not npm:
            raise FileNotFoundError("npm is required for JavaScript release artifacts")
        library = source / "kokoro.js"
        run(npm, "ci", "--no-audit", "--no-fund", cwd=library)
        run(npm, "run", "build", cwd=library)
        run(npm, "test", cwd=library)
        run(npm, "pack", "--pack-destination", str(output), cwd=library)
        demo = library / "demo"
        run(npm, "ci", "--no-audit", "--no-fund", cwd=demo)
        run(npm, "run", "lint", cwd=demo)
        run(npm, "run", "build", cwd=demo)
        shutil.make_archive(str(output / "kokoro-web-production"), "zip", demo / "dist")
    if args.website:
        npm = shutil.which("npm.cmd" if os.name == "nt" else "npm")
        if not npm:
            raise FileNotFoundError("npm is required for website release artifacts")
        website = source / "website"
        run(npm, "ci", "--no-audit", "--no-fund", cwd=website)
        run(npm, "run", "build", cwd=website)
        shutil.make_archive(
            str(output / "kokoro-onnx-website"), "zip", website / "build"
        )
    cpu_lock = source / "requirements-windows-cpu.lock"
    if cpu_lock.is_file():
        shutil.copyfile(cpu_lock, output / cpu_lock.name)
    verify_source()
    provenance = {
        "repository": manifest["project"]["urls"]["Repository"],
        "commit": commit,
        "package": manifest["project"]["name"],
        "version": manifest["project"]["version"],
        "python": platform.python_version(),
        "build_platform": platform.platform(),
        "source": "clean Git worktree at the recorded commit",
        "artifacts": {
            path.name: digest(path)
            for path in sorted(output.iterdir())
            if path.is_file() and not path.name.startswith(".")
        },
    }
    (output / "provenance.json").write_text(
        json.dumps(provenance, indent=2) + "\n", encoding="utf-8"
    )
    checksums = [
        f"{digest(path)}  {path.name}"
        for path in sorted(output.iterdir())
        if path.is_file() and not path.name.startswith(".")
    ]
    (output / "SHA256SUMS.txt").write_text(
        "\n".join(checksums) + "\n", encoding="utf-8"
    )
    print(json.dumps(provenance, indent=2))


if __name__ == "__main__":
    main()
