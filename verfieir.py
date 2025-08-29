import os
import hashlib
import csv

def get_file_hash(file_path, hash_algo="sha256"):
    """Calculate file hash."""
    hash_func = hashlib.new(hash_algo)
    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_func.update(chunk)
        return hash_func.hexdigest()
    except Exception as e:
        return None

def verify_hashes(csv_file, hash_algo="sha256"):
    """Verify files against stored hashes."""
    results = []

    with open(csv_file, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            file_path = row["File Path"]
            saved_hash = row[f"{hash_algo.upper()} Hash"]

            if not os.path.exists(file_path):
                results.append((file_path, "MISSING"))
                continue

            current_hash = get_file_hash(file_path, hash_algo)
            if current_hash == saved_hash:
                results.append((file_path, "OK"))
            else:
                results.append((file_path, "MODIFIED"))

    return results

if __name__ == "__main__":
    csv_file = input("Enter the CSV file path with stored hashes: ").strip()
    hash_algo = "sha256"  # must match the one you used for storing
    results = verify_hashes(csv_file, hash_algo)

    print("\nVerification Results:")
    for file_path, status in results:
        print(f"{file_path} --> {status}")
