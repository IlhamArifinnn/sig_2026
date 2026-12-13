from django.contrib.staticfiles import finders
from django.test import TestCase, override_settings


@override_settings(ALLOWED_HOSTS=['testserver', 'localhost'])
class PetaIndonesiaViewTest(TestCase):
    def test_routes_return_200(self):
        for route in [
            '/welcome/',
            '/petasatu/',
            '/petadua/',
            '/petaindonesia/provinsi/',
            '/petaindonesia/petani_jawa/',
        ]:
            resp = self.client.get(route)
            self.assertEqual(resp.status_code, 200, f'{route} returned {resp.status_code}')

    def test_static_json_and_geojson_files_exist(self):
        expected = [
            'json/provinces.json',
            'json/petani_jawa.json',
            'json/31.geojson',
            'json/32.geojson',
            'json/33.geojson',
            'json/34.geojson',
            'json/35.geojson',
            'json/36.geojson',
        ]
        for path in expected:
            self.assertIsNotNone(finders.find(path), f'Static file not found: {path}')
