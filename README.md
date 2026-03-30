# 👻 UnknowmGhost (The Metadata Hunter)

`UnknowmGhost` is a powerful OSINT tool designed to extract hidden **Metadata (EXIF data)** from images. It reveals the "Ghost Data" hidden within files, making it a must-have for digital forensics and privacy audits.

---

## 🔥 Key Features
* 📍 **GPS Tracking:** Automatically extracts coordinates and generates a direct **Google Maps link**.
* 📱 **Device Recon:** Identify the exact phone or camera model (e.g., iPhone, Samsung) used to take the photo.
* 📅 **Original Timestamps:** Shows the exact date and time the image was captured, even if it was edited later.
* ⚡ **Optimized for Termux:** Built to be lightweight and fast for mobile terminal users.

---

## 🛠️ Installation & Setup

Before running the script, ensure you have **Python** and the **Pillow** library installed in your environment (Termux/Linux/Windows):

```bash
# Update packages
pkg update && pkg upgrade

# Install Python if not already installed
pkg install python

# Install required library
pip install Pillow

🚀 How to Use
Place your target image in the same folder as ghost.py.
git clone https://github.con/kohabdull471-dot/UnknownGhost
python ghost.py
