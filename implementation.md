# Implementation Instructions: SP2 Terrain Reconstruction

This guide explains how to deploy the SP2 Map reconstruction pipeline.

## 1. Environment Setup
### Python (Converter)
Ensure you have the following packages:
```bash
pip install numpy trimesh pillow
```

### Web (Viewer)
The viewer requires `three` and its addons. If using a standard bundler (Vite, Webpack):
```bash
npm install three
```

## 2. Data Preparation
1. Create the `ImportedData` folder (or update paths in `converter.py`).
2. Map your segments:
   - `Terrains/`: Contains `.raw` files (e.g., `SPN_0_0.raw`).
   - `SplatPool/`: Contains alpha texture layers (e.g., `a0_pid2737.png`).
3. Ensure `splatmap_config.json` is present to map segment names to their texture PathIDs.

## 3. Conversion Workflow
Run the conversion script to generate the GLB grid:
```bash
python converter.py
```
This will populate the `Tileset/` directory with 12 colorized 3D models.

## 4. Viewing the Map
1. Use a local web server to serve the root directory.
2. The `viewer.js` will automatically look for the 12 segments in the `Tileset/` folder.
3. The camera will auto-center once all 12 files are confirmed as loaded in the browser console.

## 5. Troubleshooting
- **Missing Tile**: Check the browser console for 404 errors. Ensure `Tileset/` contains all files from `SPN_0_0` to `SPN_1_5`.
- **Misalignment**: Verify that `converter.py` is using `indexing='ij'` for the meshgrid and `np.rot90(z_data, -1)` for the heightmap rotation.
