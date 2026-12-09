# SDMV project repository

Your working repository for LM Sports Data Management & Visualisation. Every lab adds to it,
and by Week 10 it is the skeleton of your Assessment 1 repository. We work in **Positron**, keep
the code on **GitHub**, and use one Python environment called **sdmv** all module.

## First time (Week 1)

1. Sign in to [GitHub](https://github.com) (create a free account with your University email if you
   don't have one). Open the module template, **https://github.com/sdmv-2027/sdmv-template**, and click
   **Use this template ▸ Create a new repository**. Set **Owner** to your own account, call it
   `sdmv-project` and make it **Private**. This is your repository for the whole module.
   In it, open **Settings ▸ Collaborators** and add the module lead's GitHub username (on Canvas), so
   the module team can see it. Lab work is not marked.
2. Clone **your** repository (not `sdmv-template`) into a **local folder, not OneDrive** (Quarto and
   Git both misbehave inside OneDrive). On your repository's page, click the green **Code** button and
   copy the **HTTPS** address. Then, in Positron, **Terminal ▸ New Terminal**:

   ```
   cd C:\Users\<you>
   git clone https://github.com/<your-username>/sdmv-project.git sdmv
   ```

   Paste your own address in the second line. On a Mac, use `cd ~` instead of the first line.
   The first clone opens a browser window to sign in to GitHub. You now have a folder called `sdmv`.
3. Tell Git who you are (once per computer):

   ```
   git config --global user.name "Your Name"
   git config --global user.email "you@student.bham.ac.uk"
   ```
4. In Positron: **File ▸ Open Folder** and choose the repository folder.
5. Get the Week 1 data. In Positron's terminal (**Terminal ▸ New Terminal**), run:

   ```
   python src/get_data.py week01
   ```

   It downloads the data pack and unpacks it into `data/raw/`. Raw data never goes into Git, so
   each week's data comes this way. If the download fails, get the zip from Canvas and run
   `python src/get_data.py week01 --zip <path to the zip>`.
6. Open `notebooks/00_env_check.ipynb`, choose the kernel **Python 3.12 (Conda: sdmv)** at the top
   right, and run all cells. Every line should say OK.

### On a cluster PC

- Start **Git** and then **Positron** from AppsAnywhere. The sdmv environment is already installed.
- New terminals in this folder open as a Command Prompt with sdmv active (the prompt starts
  with `(sdmv)`). If one doesn't, type `activate_sdmv`. PowerShell can't activate conda on cluster PCs.
- If Positron asks whether you trust the folder's authors, choose **Yes**: that lets it use the
  terminal settings in `.vscode/settings.json`.
- Your local folder may be cleared when you log out, so **push at the end of every session**.
  Next time, clone again and run `python src/get_data.py week01` (it takes a few seconds).

### On your own laptop

Install [Miniforge](https://conda-forge.org/download/), [Positron](https://positron.posit.co/) and
[Git](https://git-scm.com/) (all free). Then, once, in a **Miniforge Prompt** (Windows) or terminal (Mac),
from the repository folder:

```
conda env create -f environment.yml
```

If you have Anaconda or another conda installed too, run `conda info --base` to check you're using
Miniforge. If Positron doesn't list the sdmv interpreter, use **Discover all interpreters** in its picker.

## Rendering with Quarto

Render from Positron's terminal (sdmv active, repository outside OneDrive):

```
quarto preview reports/my_report.qmd     # live preview, re-renders when you save
quarto render reports/my_report.qmd      # final build
```

On cluster PCs, Quarto may print `WARN: Error removing file ... Access is denied` at the end.
That is harmless: check for the line `Output created`.

## Folders

| Folder | What goes in it |
| --- | --- |
| `data/raw/` | The data packs, exactly as downloaded. Read-only, never committed. |
| `data/processed/` | Anything you produce from raw data (cleaned tables, Parquet files, the database). |
| `notebooks/` | One notebook per lab or analysis step, numbered in order. |
| `src/` | Reusable Python functions (`sdmv_helpers.py` to start with). |
| `sql/` | SQL files from Week 4. |
| `figures/` | Every figure you save. |
| `reports/` | Data dictionaries, checks and rendered reports. |

## Safe data, from Week 1

Before you download or use any data, or open an AI tool:

1. **Approved data only:** Wyvern data, approved open datasets, or your approved Wyvern variant for Assessment 1.
2. **Check licence and consent:** read a source's terms of use before you use it, and credit it.
3. **Store safely:** raw data stays in `data/raw/`, which `.gitignore` keeps out of GitHub. Keep this repository private.
4. **Credentials outside the repository:** API keys and passwords go in a `.env` file (git-ignored), never in a notebook or a commit.
5. **No personal or confidential data in AI tools:** use only the University-licensed assistant, and only with synthetic or non-personal open data.

## Every lab ends the same way

Commit and push (Positron's **Source Control** panel, or `git add`, `git commit`, `git push` in the
terminal), and add one line to `LOG.md`. If an AI assistant helped, add a row to the AI-use log in
`LOG.md` as well (Week 3 explains why).

## Data management (complete in Week 3)

Keep this short: a few lines under each heading for your Assessment 1 project.

- **What data:** sources, formats, and whether any of it is about real people.
- **Where it is stored:** which folders, and what stays out of GitHub.
- **Who can see it:** repository access, and anyone the data is shared with.
- **AI tools:** which tool, if any, may be used with this data, and how its use is logged.
