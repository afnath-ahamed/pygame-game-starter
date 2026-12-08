# Pygame Game Starter

A small Pygame template with a resizable window, a configurable title, and a background that fills the window. The image keeps its proportions and crops from the center as needed. On Windows it also redraws while you drag the window edge.

## Start a game

1. Select **Use this template** on GitHub and clone your new repository.
2. Edit `settings.toml` to set your game title, initial window dimensions, and a unique game ID for saved player preferences.
3. Replace `assets/background-image.png` or point `background` to another image. Keep important art away from the edges so it survives cropping in tall or wide windows.

Run with Python 3.12. A virtual environment is recommended.

```sh
python -m pip install -r requirements.txt
python main.py
```

The title menu includes **Start Game**, **Settings**, and **Quit**. Use the mouse or the arrow keys and Enter. Escape returns to the title from the game or settings screen. Display mode is saved separately for each player. Add your gameplay rendering and input to the game screen represented by `Screen.GAME`.

Run the same tests used in CI with `python -m unittest discover -s tests -v`.

## Settings

- **Display** selects window mode, window size, and frame rate. Confirm fullscreen
  changes within 10 seconds or the previous mode returns.
- **Audio** shows the status of audio support. Volume controls will appear once
  audio is connected.
- **Accessibility** adjusts UI scale, text size, and the contrast of focus outlines.
- **Controls** rebinds menu navigation, value adjustment, Confirm, and Back.
  Select a primary or alternate slot and press a key. Use **Clear Binding** or
  **Cancel** in the prompt as needed. Conflicts offer a swap or move when the
  other action can keep a usable key. Enter and Escape are always available,
  and Tab changes focus.

Display mode, a chosen window preset, accessibility, and bindings save to your
user preferences. Drag resizing only affects the current session. Restore Defaults
applies to the selected category.

## Project layout

`main.py` launches the game. `game/app.py` handles the window and screen
transitions, `game/menu.py` handles menu drawing and input, and
`game/config.py` loads the project defaults. Images live in `assets/`
and automated checks in `tests/`.

Edit `theme.toml` to customize the menu palette, button and focus borders,
font sizes, and layout in logical pixels. To use your own font, put the font
file in `assets/` and set `typography.font_file` to its path. The default uses
Pygame's bundled font.

`game/controls.py` defines the actions and default bindings. Screen input calls
`bindings.matches(action, key)` so a saved remap changes behavior as well as
the label in Settings. Add new actions here when their gameplay behavior exists.

Edit `theme.toml` to customize the menu palette, button and focus borders,
font sizes, and layout in logical pixels. To use your own font, put the font
file in `assets/` and set `typography.font_file` to its path. The default uses
Pygame's bundled font.

## Protect the default branch

A repository generated from this template gets the workflow files. Set up protection in the new repository after both checks pass. Run **Tests** from the **Actions** tab if a first run is needed.

Under **Settings → Rules → Rulesets**, create an active branch ruleset targeting the default branch. Require pull requests with **0 approvals** and require **Starter tests on windows-latest** and **Starter tests on ubuntu-latest** from GitHub Actions. Block force pushes and restrict deletions. Keep the bypass list empty and leave **Allow auto-merge** off for manual merges.
