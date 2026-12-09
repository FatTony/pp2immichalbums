import requests

# --- CONFIGURATION ---
PP_URL = "http://YOUR-PHOTOPRISM-URL:2342"
PP_TOKEN = "YOUR_PHOTOPRISM_API_TOKEN"

IMMICH_URL = "http://YOUR-IMMICH-URL:2283"
IMMICH_API_KEY = "YOUR_IMMICH_API_KEY"

# Optional: Base path of the external library inside the Immich container (leave empty for automatic suffix matching)
# Example: "/usr/src/app/external/" (always include a trailing slash /)
IMMICH_BASE_PATH = "" 
# ---------------------

pp_headers = {"Authorization": f"Bearer {PP_TOKEN}"}
immich_headers = {"x-api-key": IMMICH_API_KEY, "Accept": "application/json"}

# 1. Fetch all albums from PhotoPrism
pp_albums = requests.get(f"{PP_URL}/api/v1/albums?count=1000&type=album", headers=pp_headers).json()

for album in pp_albums:
    uid = album["UID"]
    title = album["Title"]
    print(f"\nProcessing album: {title} ({uid})...")

    # Fetch photos for the current album from PhotoPrism
    pp_photos = requests.get(f"{PP_URL}/api/v1/photos?count=5000&album={uid}", headers=pp_headers).json()
    asset_ids = []

    for photo in pp_photos:
        # Relative path in PhotoPrism (e.g., '2024/05/image.jpg')
        rel_path = photo.get("FileName", "").lstrip("/")
        if not rel_path:
            continue
            
        filename = rel_path.split("/")[-1]
        expected_suffix = f"{IMMICH_BASE_PATH}{rel_path}"

        # Search for the filename in Immich v3
        search_res = requests.post(
            f"{IMMICH_URL}/api/search/metadata",
            headers=immich_headers,
            json={"originalFileName": filename}
        )
        
        if search_res.status_code == 200:
            items = search_res.json().get("assets", {}).get("items", [])
            matched = False
            
            for item in items:
                immich_path = item.get("originalPath", "")
                # Exact path matching (prevents false assignments for duplicate filenames)
                if immich_path.endswith(f"/{expected_suffix}") or immich_path == expected_suffix:
                    asset_ids.append(item["id"])
                    matched = True
                    break
            
            if not matched and items:
                print(f"  [!] Filename '{filename}' found, but path differs (Expected: .../{expected_suffix})")

    # Filter unique asset IDs
    asset_ids = list(set(asset_ids))

    if asset_ids:
        # Create album in Immich v3 and assign assets
        create_res = requests.post(
            f"{IMMICH_URL}/api/albums",
            headers=immich_headers,
            json={"albumName": title, "assetIds": asset_ids}
        )
        if create_res.status_code in:
            print(f" -> Successfully created with {len(asset_ids)} assets.")
        else:
            print(f" -> Error creating album: {create_res.text}")
    else:
        print(" -> No matching assets found in Immich.")
