Get each week's data with one command in Positron's terminal, from the repository folder:

```
python src/get_data.py week01
```

It downloads the data pack and unpacks it here, so that you have `data/raw/running/`, `data/raw/commercial/`, `data/raw/football/` and `data/raw/backbone/`. If the download fails, get the zip from Canvas and run `python src/get_data.py week01 --zip <path to the zip>`.

Raw data is never committed to Git (see `.gitignore`). Treat it as read-only: write anything you change to `data/processed/`.
