import os

def delete_file(file_path):
    try:
        os.remove(file_path)
        return True
    except Exception:
        return False
    