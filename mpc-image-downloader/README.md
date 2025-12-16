# MPC Image Downloader (Windows GUI)

Windows desktop GUI to query and download satellite imagery from the Microsoft Planetary Computer (MPC) via STAC.

## Status

This folder is the start of the v1.0 implementation (scaffold + core modules). The app is intentionally split into:

- GUI (PySide6) layer
- controllers (application logic)
- services (MPC STAC, download, clip)
- workers (thread pool jobs)
- utilities (validation, logging)

## Local dev (source)

1. Create and activate a virtual environment (Python 3.11 recommended).
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Install this package in editable mode:

```bash
pip install -e .
```

4. Run:

```bash
python -m mpc_image_downloader
```

## Windows packaging (PyInstaller)

See `docs/packaging_windows.md`.
