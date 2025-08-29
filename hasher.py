import os
import hashlib
import csv

def get_file_hash(file_path, hash_algo="sha256"):
    """Calculate file hash using the given algorithm (default: sha256)."""
    hash_func = hashlib.new(hash_algo)
    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_func.update(chunk)
        return hash_func.hexdigest()
    except Exception as e:
        return f"Error: {e}"

def hash_files_in_directory(root_dir, output_csv, hash_algo="sha256"):
    """Hash files in root directory and 1-degree subfolders, save to CSV."""
    rows = []
    
    # Walk through root_dir but limit depth to 1
    for entry in os.scandir(root_dir):
        if entry.is_file():  # Files in root_dir
            file_hash = get_file_hash(entry.path, hash_algo)
            rows.append([entry.path, file_hash])
        elif entry.is_dir():  # First-level subfolder
            for sub_entry in os.scandir(entry.path):
                if sub_entry.is_file():
                    file_hash = get_file_hash(sub_entry.path, hash_algo)
                    rows.append([sub_entry.path, file_hash])

    # Write results to CSV
    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["File Path", f"{hash_algo.upper()} Hash"])
        writer.writerows(rows)

    print(f"[+] Hashes saved to {output_csv}")

if __name__ == "__main__":
    root_directory = input("Enter the directory path: ").strip()
    output_file = "file_hashes.csv"
    hash_files_in_directory(root_directory, output_file, hash_algo="sha256")
