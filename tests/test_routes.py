import unittest
from service import create_app, db


class TestAccountRoutes(unittest.TestCase):

    def setUp(self):
        self.app = create_app({"SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:", "TESTING": True})
        with self.app.app_context():
            db.create_all()
        self.client = self.app.test_client()

    def test_list_accounts(self):
        response = self.client.get("/accounts")
        self.assertEqual(response.status_code, 200)

    def test_create_account(self):
        response = self.client.post(
            "/accounts",
            json={
                "name": "Test User",
                "email": "test@example.com"
            }
        )
        self.assertEqual(response.status_code, 201)

    def test_read_account(self):
        response = self.client.get("/accounts/99999")
        self.assertEqual(response.status_code, 404)

    def test_update_account(self):
        response = self.client.put(
            "/accounts/99999",
            json={"name": "Updated"}
        )
        self.assertEqual(response.status_code, 404)

    def test_delete_account(self):
        response = self.client.delete("/accounts/99999")
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()


class TestSecurityHeaders(unittest.TestCase):

    def setUp(self):
        self.app = create_app({
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "TESTING": True
        })
        self.client = self.app.test_client()

    def test_security_headers(self):
        response = self.client.get("/accounts")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.headers.get("X-Frame-Options"),
            "SAMEORIGIN"
        )
        self.assertEqual(
            response.headers.get("X-Content-Type-Options"),
            "nosniff"
        )

    def test_cors_headers(self):
        response = self.client.get(
            "/accounts",
            headers={"Origin": "http://example.com"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(
            response.headers.get("Access-Control-Allow-Origin")
        )
