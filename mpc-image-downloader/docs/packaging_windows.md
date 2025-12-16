# Packaging on Windows (PyInstaller, one-folder)

This app depends on geospatial libraries (GDAL/PROJ via rasterio/geopandas). Packaging on Windows can be sensitive to environment setup.

## Recommended approach

1. Use Python 3.11 x64.
2. Create a clean venv.
3. Install dependencies from `requirements.txt`.
4. Install PyInstaller:

```bash
pip install pyinstaller
```

## Build

From `rs-toolkit/mpc-image-downloader/`:

```bash
pyinstaller --noconfirm --clean --onedir --name mpc-image-downloader \
  --collect-all PySide6 \
  --collect-all rasterio \
  --collect-all fiona \
  --collect-all pyproj \
  -m mpc_image_downloader
```

Notes:
- `--collect-all` for `fiona/pyproj/rasterio` is often needed because of binary data files.
- If PROJ data is not found at runtime, ensure `pyproj.datadir` is bundled.

## Smoke test

Run the produced executable and validate:
- bbox entry validation
- shapefile selection and bbox extraction
- query returns results
- download writes GeoTIFFs and logs

