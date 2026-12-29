"""Fetch the versioned model archives, verify each before extracting it."""
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tarfile
import tempfile
import threading

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "web" / "public"
REPO = os.environ.get("TITANIC_REPO", "mike1360/titanic-walkthrough")
SUMS = json.loads((ROOT / "assets.json").read_text())


# Different archives contain files in the same room directory. tarfile
# can race while creating that directory. Only downloads run in parallel.
extract_lock = threading.Lock()


def fetch(item):
    name, expected = item
    with tempfile.TemporaryDirectory() as tmp:
        archive = Path(tmp) / name
        if os.environ.get("TITANIC_USE_GH"):
            subprocess.run(["gh", "release", "download", "assets", "-R", REPO,
                            "-p", name, "-D", tmp], check=True)
        else:
            url = f"https://github.com/{REPO}/releases/download/assets/{name}"
            subprocess.run(["curl", "--proto", "=https", "--fail", "--silent",
                            "--show-error", "--location", "--retry", "4",
                            "--output", str(archive), url], check=True)
        with archive.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest != expected:
            raise ValueError(f"Checksum mismatch for {name}")
        with extract_lock, tarfile.open(archive, "r|gz") as bundle:
            for member in bundle:
                if not member.isfile():
                    raise ValueError(f"Unexpected archive member {member.name}")
                bundle.extract(member, PUBLIC, filter="data", set_attrs=False)
    print(f"Verified and installed {name}", flush=True)


if __name__ == "__main__":
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
        list(pool.map(fetch, SUMS.items()))
