import json
from urllib.request import Request, urlopen

from django.shortcuts import render

BMKG_URL = "https://data.bmkg.go.id/DataMKG/TEWS/gempaterkini.json"
# BMKG menolak (403) User-Agent pendek seperti "Mozilla/5.0", jadi pakai UA browser lengkap
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/130.0 Safari/537.36",
    "Accept": "application/json",
}


def olah_gempa(data, jumlah=15):
    """Ubah JSON BMKG jadi list dict siap pakai (lat/lon/magnitudo/kedalaman numerik)."""
    hasil = []
    for g in data["Infogempa"]["gempa"][:jumlah]:
        lat, lon = (float(x) for x in g["Coordinates"].split(","))
        hasil.append({
            "tanggal": g["Tanggal"],
            "jam": g["Jam"],
            "lat": lat,
            "lon": lon,
            "magnitudo": float(g["Magnitude"]),
            "kedalaman": int(g["Kedalaman"].split()[0]),
            "wilayah": g["Wilayah"],
            "potensi": g["Potensi"],
        })
    return hasil


def gempaterkini(request):
    error = None
    try:
        req = Request(BMKG_URL, headers=HEADERS)
        with urlopen(req, timeout=10) as resp:
            gempa = olah_gempa(json.load(resp))
    except Exception as e:  # jaringan putus / format JSON berubah
        gempa, error = [], f"Gagal mengambil data BMKG: {e}"
    return render(request, "gempabumi/gempabumi.html", {"gempa": gempa, "error": error})
