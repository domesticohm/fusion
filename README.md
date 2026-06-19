# BoxMaker — Fusion 360 Add-In Example

A minimal Fusion 360 Python add-in for testing the add-in workflow end to end. It
adds a **Box Maker** command to the **SOLID > Create** panel that prompts for
width, depth, and height, then extrudes a box.

## Project layout

```
BoxMaker/
  BoxMaker.py         # add-in entry point (run/stop) + command logic
  BoxMaker.manifest    # metadata Fusion reads to load the add-in
```

Fusion 360 add-ins must live in a folder whose name matches the `.py`/`.manifest`
file name (`BoxMaker/BoxMaker.py`), so don't rename one without the other.

## Install / test in Fusion 360

1. Open Fusion 360.
2. Go to **Utilities > Add-Ins > Scripts and Add-Ins...** (or press `Shift+S`).
3. On the **Add-Ins** tab, click the green **+** next to "My Add-Ins" and select
   the `BoxMaker` folder from this repo.
4. Select **BoxMaker** in the list and click **Run**.
5. Go to the **SOLID** tab — a **Box Maker** button appears in the **Create**
   panel. Click it, enter dimensions, and click OK to create the box.
6. To stop it, select it in the Add-Ins dialog and click **Stop**. Check
   **Run on Startup** if you want it to load automatically next time.

## Making changes

Edit `BoxMaker/BoxMaker.py`, then in Fusion's Scripts and Add-Ins dialog select
BoxMaker and click **Stop** then **Run** again to reload it (Fusion caches the
loaded module, so edits don't take effect until you restart the add-in).

## Adding a custom icon

The command currently uses Fusion's default icon (passed `''` as the resource
folder in `addButtonDefinition`). To use a custom one, add a `Resources/`
folder under `BoxMaker/` containing `16x16.png` and `32x32.png` (plus optional
dark-theme variants), and point `addButtonDefinition` at that folder path.

## License

MIT — see [LICENSE](LICENSE).
