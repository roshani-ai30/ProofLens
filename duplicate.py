import hashlib
import imagehash
from PIL import Image


def calculate_sha256(image_path):
    with open(image_path, "rb") as file:
        file_data = file.read()

    return hashlib.sha256(file_data).hexdigest()


def calculate_phash(image_path):
    image = Image.open(image_path)

    return str(imagehash.phash(image))


def check_duplicate(image_path, database_records):
    current_sha256 = calculate_sha256(image_path)
    current_phash = calculate_phash(image_path)

    exact_duplicate = False
    similar_duplicate = False
    matched_scan_id = None
    similarity_distance = None

    for record in database_records:

        # Exact duplicate check
        if record.get("sha256") == current_sha256:
            exact_duplicate = True
            matched_scan_id = record.get("scan_id")
            similarity_distance = 0
            break

        # Similar duplicate check
        old_phash = record.get("phash")

        if old_phash:
            old_hash = imagehash.hex_to_hash(old_phash)
            current_hash = imagehash.hex_to_hash(current_phash)

            distance = current_hash - old_hash

            if distance <= 10:
                similar_duplicate = True
                matched_scan_id = record.get("scan_id")
                similarity_distance = distance

    return {
        "exact_duplicate": exact_duplicate,
        "similar_duplicate": similar_duplicate,
        "matched_scan_id": matched_scan_id,
        "similarity_distance": similarity_distance
    }