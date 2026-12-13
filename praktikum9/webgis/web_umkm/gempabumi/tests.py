from django.test import SimpleTestCase

from .views import olah_gempa


class OlahGempaTest(SimpleTestCase):
    def test_parse(self):
        contoh = {"Infogempa": {"gempa": [{
            "Tanggal": "17 Nov 2026", "Jam": "04:11:20 WIB", "Coordinates": "-6.03,131.62",
            "Magnitude": "7.1", "Kedalaman": "115 km",
            "Wilayah": "130 km BaratDaya MALUKUTENGGARA", "Potensi": "Tidak berpotensi tsunami",
        }] * 20}}
        hasil = olah_gempa(contoh)
        self.assertEqual(len(hasil), 15)
        self.assertEqual((hasil[0]["lat"], hasil[0]["lon"]), (-6.03, 131.62))
        self.assertEqual(hasil[0]["magnitudo"], 7.1)
        self.assertEqual(hasil[0]["kedalaman"], 115)
