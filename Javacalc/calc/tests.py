from django.test import TestCase


class CalculatorPageTests(TestCase):
    def test_homepage_renders_calculator(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Standard Calculator")
        self.assertContains(response, 'data-action="equals"')
