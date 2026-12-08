# Pygame Game Starter

A small Pygame template with a resizable window, a configurable title, and a background that fills the window. The image keeps its proportions and crops from the center as needed. On Windows it also redraws while you drag the window edge.

## Start a game

1. Select **Use this template** on GitHub and clone your new repository.
2. Edit `settings.toml` to set your game title and initial window dimensions.
3. Replace `assets/background-image.png` or point `background` to another image. Keep important art away from the edges so it survives cropping in tall or wide windows.

Run with Python 3.12. A virtual environment is recommended.

```sh
python -m pip install -r requirements.txt
python main.py
```

Run the same tests used in CI with `python -m unittest discover -s tests -v`.

## Protect the default branch

A repository generated from this template gets the workflow files. Set up protection in the new repository after both checks pass. Run **Tests** from the **Actions** tab if a first run is needed.

Under **Settings → Rules → Rulesets**, create an active branch ruleset targeting the default branch. Require pull requests with **0 approvals** and require **Starter tests on windows-latest** and **Starter tests on ubuntu-latest** from GitHub Actions. Block force pushes and restrict deletions. Keep the bypass list empty and leave **Allow auto-merge** off for manual merges.
