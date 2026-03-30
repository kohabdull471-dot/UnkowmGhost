import os
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

def get_geotagging(exif):
    geotagging = {}
    for (idx, tag) in TAGS.items():
        if tag == 'GPSInfo':
            if idx not in exif:
                return None
            for (key, val) in GPSTAGS.items():
                if key in exif[idx]:
                    geotagging[val] = exif[idx][key]
    return geotagging

def get_decimal_from_dms(dms, ref):
    degrees = dms[0]
    minutes = dms[1] / 60.0
    seconds = dms[2] / 3600.0
    if ref in ['S', 'W']:
        degrees = -degrees
        minutes = -minutes
        seconds = -seconds
    return degrees + minutes + seconds

def ghost_scan(image_path):
    try:
        img = Image.open(image_path)
        exif = img._getexif()
        if not exif:
            print("\n[!] Ghost Mode: No hidden data found.")
            return

        print(f"\n[+] Scanning Ghost Data: {image_path}")
        print("-" * 40)

        # Basic Details
        for tag, value in exif.items():
            tag_name = TAGS.get(tag, tag)
            if tag_name != 'GPSInfo':
                print(f"{tag_name:20}: {value}")

        # GPS / Location Details
        gps_data = get_geotagging(exif)
        if gps_data:
            lat = get_decimal_from_dms(gps_data['GPSLatitude'], gps_data['GPSLatitudeRef'])
            lon = get_decimal_from_dms(gps_data['GPSLongitude'], gps_data['GPSLongitudeRef'])
            print(f"\n[!!!] LOCATION FOUND [!!!]")
            print(f"Latitude: {lat} | Longitude: {lon}")
            print(f"Google Maps: https://www.google.com/maps?q={lat},{lon}")
        else:
            print("\n[-] No GPS data in this file.")
            
    except Exception as e:
        print(f"[X] Error: {e}")

# Terminal UI
print("--- THE UNKNOWN: GHOST FINDER ---")
file_name = input("Enter Image Path (e.g. pic.jpg): ")
if os.path.exists(file_name):
    ghost_scan(file_name)
else:
    print("File not found!")
