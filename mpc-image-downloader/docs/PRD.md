# Product Requirements Document (PRD)

## Project Title

MPC Image Downloader – Windows GUI

## Version

v1.0 (Initial Release)

## Owner

Product / Technical Owner: TBD

## Target Users

- Remote sensing researchers
- GIS analysts
- Graduate students and academic users
- Environmental and geospatial data practitioners

## Problem Statement

Accessing and downloading satellite imagery from the Microsoft Planetary Computer currently requires scripting and familiarity with STAC APIs. This creates friction for users who want a visual, responsive, and controllable workflow to:

- Define spatial and temporal constraints
- Inspect available imagery before download
- Select only relevant scenes
- Maintain traceability and logs of downloaded data

## Goal

Develop a Windows desktop GUI application that enables users to:

1. Define a Region of Interest (ROI)
2. Query MPC datasets (e.g., Landsat, Sentinel)
3. Browse and sort available imagery with metadata
4. Select and download chosen items
5. Persist results with structured logging

---

## In-Scope Features (v1.0)

### 1. ROI Selection Module

#### Functional Requirements

Users must be able to define ROI using one of two methods:

1) Shapefile Upload

- Accept `.shp` (with required sidecar files)
- Extract bounding box (extent) automatically
- Validate geometry and CRS (auto-reproject to EPSG:4326)

2) Manual Bounding Box Input

- Upper-left (lat, lon)
- Lower-right (lat, lon)
- Numeric validation and range checking

#### Non-Functional Requirements

- ROI parsing must complete within 500 ms for typical shapefiles
- Clear visual indication of selected ROI bounds (textual; map preview optional for later versions)

---

### 2. Dataset Selection Module

#### Functional Requirements

User-selectable dataset dropdown:

- Sentinel-2 (L2A)
- Landsat 8 / 9 (Collection 2)

Dataset selection dynamically determines:

- Available metadata fields
- Cloud cover attributes
- STAC collection IDs

---

### 3. Temporal Filtering

#### Functional Requirements

- Start date and end date input
- Validation:
  - Start ≤ End
  - No future dates

Default values:

- Start: 1 year ago
- End: Today

---

### 4. MPC Query Engine

#### Functional Requirements

Send STAC queries to MPC using:

- ROI bounding box
- Dataset
- Date range

Fetch all matching items (with pagination).

Return:

- Item ID
- Acquisition date
- Cloud cover
- Platform / sensor
- Spatial footprint
- Asset list (bands)

#### Performance Requirements

- Queries must be asynchronous
- GUI must remain responsive during query execution
- Partial results may be streamed into the UI

---

### 5. Results Table (Item Selection System)

#### Functional Requirements

Display query results in a sortable table.

Columns (dataset-dependent):

- Item ID
- Date
- Cloud cover (%)
- Platform
- Tile / Path-Row

Capabilities:

- Multi-column sorting
- Row multi-selection
- Select All / Deselect All
- Metadata preview (on row click or hover)

#### Non-Functional Requirements

- Must handle ≥ 5,000 items without UI freezing
- Sorting must complete in < 300 ms

---

### 6. Download Configuration

#### Functional Requirements

User must be able to:

- Select output directory (folder picker)
- Choose assets to download (e.g., RGB, all bands)

Automatic clipping:

- Raster assets clipped to ROI extent (bbox in v1.0)

Output format:

- GeoTIFF

Naming convention:

- `{dataset}_{item_id}_{date}_{asset}.tif`

---

### 7. Download Manager

#### Functional Requirements

- Queue-based download system
- Parallel downloads (configurable, default = 2)
- Progress indicators:
  - Per-item progress
  - Overall progress
- Ability to cancel ongoing downloads

#### Reliability Requirements

- Retry logic for failed downloads
- Graceful handling of network errors

---

### 8. Logging & Reporting System

#### Functional Requirements

Automatic logging of:

- Query parameters
- Selected items
- Download status (success / failure)
- Timestamp

Log formats:

- Human-readable `.txt`
- Machine-readable `.json` or `.jsonl`

Log file stored in output directory.

---

## Out of Scope (v1.0)

- User authentication
- Cloud processing / on-the-fly mosaicking
- Visualization of raster imagery
- Map-based ROI drawing
- Non-Windows platforms

---

## Non-Functional Requirements

### Usability

- No scripting knowledge required
- Clear error messages and input validation
- Consistent Windows-native UI behavior

### Performance

- UI response time < 100 ms for interactions
- Query and download operations must not block UI thread

### Maintainability

- Modular architecture (UI / Query / Download / Logging)
- Clear separation between GUI and MPC logic

---

## Suggested Technical Stack (Non-Binding)

- Language: Python
- GUI: PySide6 (Qt)
- MPC Access: pystac-client, planetary-computer
- Geospatial: geopandas, shapely, rasterio
- Packaging: PyInstaller
- Logging: Python logging + JSON handler

---

## Success Metrics

- User can complete a query-to-download workflow in < 5 minutes
- Zero GUI freezes during large queries
- ≥ 95% successful downloads in normal network conditions
- Clear audit trail for all downloaded data

---

## Future Enhancements

- Interactive map preview (Leaflet / QWebEngine)
- Cloud cover sliders and advanced filters
- Batch export of metadata to CSV
- Cross-platform support (Linux/macOS)

