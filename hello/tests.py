from django.test import TestCase, override_settings
from django.urls import reverse


class HelloWorldTests(TestCase):
    @override_settings(ENVIRONMENT="development")
    def test_index_shows_default_environment(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Hello, World! Entorno: development")

    @override_settings(ENVIRONMENT="production")
    def test_index_shows_configured_environment(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.content.decode(), "Hello, World! Entorno: production")
