import numpy as np
import trimesh
import os
import json
from PIL import Image

# Configuration
TILE_SIZE = 1025
WORLD_SCALE = 8100.0 / 1024.0
DEFAULT_SCALE_Z = 1480.0 / 32767.0

LAYER_COLORS = np.array([
    [0.45, 0.42, 0.38], [0.40, 0.30, 0.20], [0.25, 0.45, 0.12], [0.30, 0.35, 0.18],
    [0.70, 0.72, 0.75], [0.28, 0.32, 0.15], [0.32, 0.25, 0.18], [0.50, 0.48, 0.45],
    [0.42, 0.35, 0.28], [0.55, 0.45, 0.35], [0.82, 0.75, 0.55], [0.92, 0.93, 0.95]
], dtype=np.float32)

OFFSETS = {
    "SPN_0_0": [-4050.0, -20250.0], "SPN_0_1": [-4050.0, -12150.0],
    "SPN_0_2": [-4050.0, -4050.0],  "SPN_0_3": [-4050.0, 4050.0],
    "SPN_0_4": [-4050.0, 12150.0],  "SPN_0_5": [-4050.0, 20250.0],
    "SPN_1_0": [4050.0, -20250.0],  "SPN_1_1": [4050.0, -12150.0],
    "SPN_1_2": [4050.0, -4050.0],   "SPN_1_3": [4050.0, 4050.0],
    "SPN_1_4": [4050.0, 12150.0],   "SPN_1_5": [4050.0, 20250.0]
}

def get_vertex_colors(name, splat_pool, config):
    pids = config.get(name, [-1, -1, -1])
    weights_list = []
    for i, pid in enumerate(pids):
        path = os.path.join(splat_pool, f"a{i}_pid{pid}.png")
        if not os.path.exists(path):
            weights_list.append(np.zeros((1024, 1024, 4), dtype=np.float32))
            continue
        img = Image.open(path).convert("RGBA")
        if img.size != (1024, 1024):
            img = img.resize((1024, 1024), Image.BILINEAR)
        weights_list.append(np.array(img, dtype=np.float32) / 255.0)
    
    weights = np.concatenate(weights_list, axis=-1)
    weights = np.flipud(weights)
    weights = np.rot90(weights, -1)
    
    full = np.zeros((TILE_SIZE, TILE_SIZE, 12), dtype=np.float32)
    full[:1024, :1024, :] = weights
    full[1024, :, :] = full[1023, :, :]
    full[:, 1024, :] = full[:, 1023, :]
    
    c = np.einsum('ijk,kl->ijl', full, LAYER_COLORS)
    np.clip(c, 0, 1, out=c)
    return (c * 255).astype(np.uint8).reshape(-1, 3)

def convert_tile(raw_path, out_glb, x_off, z_off, name, splat_pool, config):
    z_data = np.fromfile(raw_path, dtype=np.float32).reshape((TILE_SIZE, TILE_SIZE))
    z_data = np.rot90(z_data, -1)
    _X, _Y = np.meshgrid(np.arange(TILE_SIZE), np.arange(TILE_SIZE), indexing='ij')
    vertices = np.zeros((TILE_SIZE * TILE_SIZE, 3), dtype=np.float32)
    vertices[:, 0] = _X.ravel() * WORLD_SCALE + x_off
    vertices[:, 2] = _Y.ravel() * WORLD_SCALE + z_off
    vertices[:, 1] = z_data.ravel() * DEFAULT_SCALE_Z
    indices = np.arange(TILE_SIZE * TILE_SIZE).reshape((TILE_SIZE, TILE_SIZE))
    f1 = np.stack([indices[:-1, :-1], indices[:-1, 1:], indices[1:, :-1]], axis=-1)
    f2 = np.stack([indices[1:, :-1], indices[:-1, 1:], indices[1:, 1:]], axis=-1)
    faces = np.vstack([f1.reshape(-1, 3), f2.reshape(-1, 3)])
    colors = get_vertex_colors(name, splat_pool, config)
    mesh = trimesh.Trimesh(vertices=vertices, faces=faces, vertex_colors=colors)
    mesh.export(out_glb)
    return out_glb

def main():
    root = os.path.dirname(os.path.abspath(__file__))
    # Assuming standard project structure
    import_dir = os.path.join(os.path.dirname(root), "example", "customSP2map", "ImportedData")
    splat_config_path = os.path.join(os.path.dirname(root), "NethMapper", "splatmap_config.json")
    out_dir = os.path.join(root, "Tileset")
    os.makedirs(out_dir, exist_ok=True)
    
    with open(splat_config_path) as f:
        CONFIG = json.load(f)

    for name, pos in OFFSETS.items():
        raw_file = os.path.join(import_dir, "Terrains", f"{name}.raw")
        out_glb = os.path.join(out_dir, f"{name}.glb")
        x_off, z_off = pos[0] - 4050.0, pos[1] - 4050.0
        convert_tile(raw_file, out_glb, x_off, z_off, name, os.path.join(import_dir, "SplatPool"), CONFIG)
        print(f"Exported: {name}")

if __name__ == "__main__":
    main()
