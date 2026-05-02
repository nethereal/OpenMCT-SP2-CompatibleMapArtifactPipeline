# SimplePlanes 2 Terrain Reconstruction

This directory contains the full pipeline for reconstructing the SP2 "Island World" as a 3D-Tiles compatible grid (or direct GLB set).

## Components
1. **`importer.py`**: A scout script that recursively finds and copies the required `.raw` and `.png` files from a source directory.
2. **`converter.py`**: A Python utility to convert `.raw` heightmaps into high-fidelity GLB meshes. It implements the authoritative 12-layer MicroSplat blending logic from `MainViewer.py`.
3. **`viewer.js`**: A Three.js based viewer that uses `GLTFLoader` to parallel-load the 12-segment grid, bypassing 3D-Tiles culling issues.
4. **`index.html`**: The web entry point.

## Project Structure
- `ImportedData/Terrains/`: Source `.raw` heightmaps.
- `ImportedData/SplatPool/`: Source alpha texture layers.
- `Tileset/`: Generated 3D models.

## Quick Start
1. **Import Data**:
   - Run `python importer.py "C:\Path\To\SP2\Folder"`.
2. **Convert Data**:
   - Run `python converter.py`.
3. **View Map**:
   - Serve this directory via a local web server (e.g., `npx serve .`).
   - Open `index.html` in your browser.

## Technical Specs
- **Grid**: 2x6 Segments.
- **Scale**: 8100m x 48600m total.
- **Vertical**: 1480m range (Sea Level @ 600m).
- **Orientation**: 90° Clockwise rotation with `indexing='ij'` meshgrid.
