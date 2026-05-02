import os
import shutil
import glob

def import_sp2_data(source_path):
    """
    Scouts the provided source path for SP2 terrain data and copies it 
    into the local SP2Map structure.
    """
    target_root = os.path.dirname(os.path.abspath(__file__))
    target_terrains = os.path.join(target_root, "ImportedData", "Terrains")
    target_splat = os.path.join(target_root, "ImportedData", "SplatPool")
    
    os.makedirs(target_terrains, exist_ok=True)
    os.makedirs(target_splat, exist_ok=True)

    print(f"Scouting source: {source_path}")
    
    # 1. Import .raw Heightmaps
    # Patterns: SPN_0_0.raw, SPN_1_5.raw, etc.
    raw_count = 0
    for x in range(2):
        for y in range(6):
            pattern = os.path.join(source_path, "**", f"SPN_{x}_{y}.raw")
            found = glob.glob(pattern, recursive=True)
            if found:
                shutil.copy2(found[0], target_terrains)
                print(f"  [RAW] Found and copied: SPN_{x}_{y}.raw")
                raw_count += 1
            else:
                print(f"  [RAW] MISSING: SPN_{x}_{y}.raw")

    # 2. Import Splatmaps
    # Patterns: a0_pid*.png, a1_pid*.png, a2_pid*.png
    splat_count = 0
    splat_patterns = ["a0_pid*.png", "a1_pid*.png", "a2_pid*.png"]
    for p in splat_patterns:
        found = glob.glob(os.path.join(source_path, "**", p), recursive=True)
        for f in found:
            shutil.copy2(f, target_splat)
            splat_count += 1
    
    print(f"\nImport Summary:")
    print(f"- Heightmaps: {raw_count}/12 imported.")
    print(f"- Splatmaps:  {splat_count} textures imported.")
    
    if raw_count == 12:
        print("\nSUCCESS: All 12 terrain segments found. You can now run converter.py.")
    else:
        print("\nWARNING: Some segments are missing. Check your source folder.")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python importer.py <path_to_sp2_export_or_installation>")
    else:
        import_sp2_data(sys.argv[1])
