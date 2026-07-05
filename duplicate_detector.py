import os
import hashlib


def calculate_hash(file_path):
    """
    Calculate SHA-256 hash of a file.
    """

    hash_sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while True:
                chunk = file.read(4096)

                if not chunk:
                    break

                hash_sha256.update(chunk)

        return hash_sha256.hexdigest()

    except Exception:
        return None


def find_duplicates(folder_path):
    """
    Find duplicate files in the selected folder.
    Returns a list of duplicate file paths.
    """

    hashes = {}
    duplicates = []

    for root, dirs, files in os.walk(folder_path):

        for file in files:

            file_path = os.path.join(root, file)

            file_hash = calculate_hash(file_path)

            if file_hash is None:
                continue

            if file_hash in hashes:

                # First duplicate milte hi original file bhi add karo
                if hashes[file_hash] not in duplicates:
                    duplicates.append(hashes[file_hash])

                duplicates.append(file_path)

            else:
                hashes[file_hash] = file_path

    return duplicates