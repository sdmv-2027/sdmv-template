"""Download a week's Wyvern data pack into data/raw/.

    python src/get_data.py week01            # from the repository folder
    python ../src/get_data.py week01         # from notebooks/
    python src/get_data.py week01 --force    # download again, replacing what is there
    python src/get_data.py week01 --zip C:\\Users\\you\\Downloads\\wyvern_data_week01.zip   # use a zip you already have

The data packs are attached to releases of the module's GitHub template repository, so they
never sit in your repository's history. Raw data stays out of Git: .gitignore keeps data/raw/ out.
"""
import argparse, os, shutil, sys, tempfile, urllib.request, zipfile
from pathlib import Path

# Set once by the module team: the GitHub repository whose releases hold the data packs
DATA_REPO = "sdmv-2027/sdmv-template"
URL = "https://github.com/{repo}/releases/download/data-{week}/wyvern_data_{week}.zip"

# Folders each pack must create in data/raw/ (used to check the download and to skip repeat downloads)
EXPECTED = {
    "week01": ["backbone", "commercial", "football", "running"],
}


def repo_root():
    here = Path.cwd()
    for p in [here, *here.parents]:
        if (p / "environment.yml").exists():
            return p
    sys.exit(f"Can't find the repository folder (no environment.yml above {here}). Run this from your repository.")


def download(url, dest):
    print(f"Downloading {url}")
    try:
        with urllib.request.urlopen(url, timeout=120) as r, open(dest, "wb") as f:
            size, done = int(r.headers.get("Content-Length") or 0), 0
            while chunk := r.read(1 << 20):
                f.write(chunk); done += len(chunk)
                if size:
                    print(f"\r  {done / 1e6:.1f} of {size / 1e6:.1f} MB", end="", flush=True)
        print()
    except Exception as e:
        sys.exit(f"\nDownload failed ({type(e).__name__}: {e}).\n"
                 "Download the zip from the link on Canvas instead, then run:\n"
                 "  python src/get_data.py WEEK --zip <path to the zip>")


def unpack(zip_path, raw):
    with zipfile.ZipFile(zip_path) as z:
        names = [n for n in z.namelist() if not n.startswith("__MACOSX")]
        tops = {n.split("/")[0] for n in names}
        # Some zips wrap everything in one folder: strip it so files land directly in data/raw/
        strip = len(tops) == 1 and all("/" in n for n in names)
        for n in names:
            rel = n.split("/", 1)[1] if strip else n
            if not rel or rel.endswith("/"):
                continue
            target = (raw / rel).resolve()
            if raw.resolve() not in target.parents:
                sys.exit(f"Refusing to write outside data/raw/: {n}")
            target.parent.mkdir(parents=True, exist_ok=True)
            with z.open(n) as src, open(target, "wb") as dst:
                shutil.copyfileobj(src, dst)
    return len(names)


def main():
    ap = argparse.ArgumentParser(description="Download a week's Wyvern data pack into data/raw/.")
    ap.add_argument("week", help="for example week01")
    ap.add_argument("--force", action="store_true", help="download again even if the data is already there")
    ap.add_argument("--zip", help="use a zip you have already downloaded instead")
    a = ap.parse_args()
    week = a.week.lower()
    root = repo_root(); raw = root / "data" / "raw"; raw.mkdir(parents=True, exist_ok=True)
    expected = EXPECTED.get(week, [])

    if expected and not a.force and not a.zip and all((raw / d).is_dir() for d in expected):
        print(f"{week} data is already in data/raw/ ({', '.join(expected)}). Use --force to download it again.")
        return

    if a.zip:
        zip_path = Path(a.zip).expanduser()
        if not zip_path.exists():
            sys.exit(f"No file at {zip_path}")
        n = unpack(zip_path, raw)
    else:
        if DATA_REPO.startswith("OWNER/"):
            sys.exit("The data download link isn't set up yet. Download the zip from Canvas and use --zip.")
        url = os.environ.get("SDMV_DATA_URL") or URL.format(repo=DATA_REPO, week=week)
        with tempfile.TemporaryDirectory() as tmp:
            zp = Path(tmp) / f"wyvern_data_{week}.zip"
            download(url, zp)
            n = unpack(zp, raw)

    missing = [d for d in expected if not (raw / d).is_dir()]
    if missing:
        sys.exit(f"Unpacked {n} files, but these folders are missing from data/raw/: {', '.join(missing)}")
    print(f"Done: {n} files in {raw}" + (f" ({', '.join(expected)})" if expected else ""))


if __name__ == "__main__":
    main()
