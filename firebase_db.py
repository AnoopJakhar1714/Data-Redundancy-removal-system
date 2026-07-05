import firebase_admin
from firebase_admin import credentials, firestore

db = None

try:
    # Firebase initialize only once
    if not firebase_admin._apps:
        cred = credentials.Certificate("data-redundancy-cloud-firebase-adminsdk-fbsvc-8521bc6b6e.json")
        firebase_admin.initialize_app(cred)

    db = firestore.client()
    print("✅ Firebase Connected Successfully!")

except Exception as e:
    print("❌ Firebase Connection Error:", e)


def save_scan_cloud(folder, duplicate_count, space_saved):

    if db is None:
        return

    try:
        db.collection("scan_history").add({
            "folder": folder,
            "duplicate_count": duplicate_count,
            "space_saved_mb": space_saved
        })

        print("☁️ Scan History Saved to Firebase")

    except Exception as e:
        print("❌ Firebase Save Error:", e)