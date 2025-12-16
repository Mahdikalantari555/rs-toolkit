# Technical Design Document (TDD)

## Project Title

MPC Image Downloader – Windows GUI

## Version

v1.0

## Document Purpose

This document describes the technical architecture, module design, data flow, threading model, and implementation details for building a responsive Windows GUI application that queries, filters, and downloads satellite imagery from the Microsoft Planetary Computer (MPC).

---

## 1. System Overview

### High-Level Architecture

The system follows a layered architecture with strict separation of concerns:

- Presentation: PySide6 GUI
- Application Logic: Controllers / Services
- Data Access: MPC STAC Client
- Utilities: Logging, IO, Validation

Key design principle: the GUI never directly calls MPC APIs; it interacts through service interfaces and background workers.

---

## 2. Technology Stack

- Language: Python 3.11+ (packaging targets Windows 10+)
- GUI: PySide6 (Qt 6)
- Async / Threading: QThreadPool + QRunnable
- MPC Access: pystac-client, planetary-computer
- Geospatial: geopandas, shapely, rasterio, pyproj
- Packaging: PyInstaller (one-folder build)
- Logging: logging + JSON output

---

## 3. Module Structure (in this repo)

See folder layout under [`rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/:1).

Key areas:

- UI widgets in [`ui/`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/ui/:1)
- Controllers in [`controllers/`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/controllers/:1)
- Services in [`services/`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/services/:1)
- Workers in [`workers/`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/workers/:1)
- Utilities in [`utils/`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/utils/:1)
- Dataset config in [`config/datasets.yaml`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/config/datasets.yaml:1)

---

## 4. GUI Layer Design

### 4.1 Main Window

The main window hosts:

- ROI panel
- Dataset/date panel
- Results table
- Download panel

### 4.2 ROI Panel

Inputs:

- Shapefile selector
- BBox numeric inputs

Output:

- Normalized bbox (EPSG:4326) shown as text

Validation occurs:

- as the bbox becomes complete (label updates)
- and again before a query runs

---

## 5. Application Logic (Controllers)

### 5.1 ROIController

Responsibilities:

- Parse shapefile
- Validate CRS is present
- Extract bbox
- Reproject to EPSG:4326

Implementation: [`ROIController`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/controllers/roi_controller.py:1)

### 5.2 QueryController

Responsibilities:

- Build query model from UI inputs
- Dispatch background query worker
- Emit batches into results table

Implementation: [`QueryController`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/controllers/query_controller.py:1)

---

## 6. Data Models

- Query model: [`QueryModel`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/models/query.py:1)
- Item model: [`ItemModel`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/models/item.py:1)

---

## 7. MPC Service Layer

### MPCService

Encapsulates STAC logic:

- opens MPC STAC endpoint
- runs search with pagination
- signs items using planetary-computer
- maps item fields into `ItemModel`
- applies optional max cloud cover filter

Implementation: [`MPCService.search_items()`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/services/mpc_service.py:1)

---

## 8. Worker & Threading Model

### QueryWorker

- Runs STAC query in background
- Emits results in batches (default 100)
- Supports cancellation via shared flag

Implementation: [`QueryWorker`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/workers/query_worker.py:1)

---

## 9. Configuration Management

Datasets are configured in YAML and loaded at runtime:

- [`load_registry()`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/services/dataset_registry.py:1)
- [`datasets.yaml`](rs-toolkit/mpc-image-downloader/src/mpc_image_downloader/config/datasets.yaml:1)

---

## 10. Packaging & Deployment

PyInstaller one-folder build guidance is documented in:

- [`docs/packaging_windows.md`](rs-toolkit/mpc-image-downloader/docs/packaging_windows.md:1)

---

## 11. Testing Strategy (v1)

Unit tests cover:

- bbox validation: [`test_validation.py`](rs-toolkit/mpc-image-downloader/tests/test_validation.py:1)
- dataset registry parsing: [`test_dataset_registry.py`](rs-toolkit/mpc-image-downloader/tests/test_dataset_registry.py:1)

