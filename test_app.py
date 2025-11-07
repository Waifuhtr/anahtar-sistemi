
import unittest
import json
from datetime import datetime, timedelta
import os
from app import app

class TestApp(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.keys = {
            "valid_key": (datetime.now() + timedelta(days=1)).isoformat(),
            "expired_key": (datetime.now() - timedelta(days=1)).isoformat()
        }
        with open('keys.json', 'w') as f:
            json.dump(self.keys, f)

    def tearDown(self):
        pass

    def test_valid_key(self):
        response = self.app.get('/check_key/valid_key')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['status'], 'ACCESS GRANTED')

    def test_expired_key(self):
        response = self.app.get('/check_key/expired_key')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['status'], 'ACCESS DENIED: Key has expired.')

    def test_invalid_key(self):
        response = self.app.get('/check_key/invalid_key')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['status'], 'ACCESS DENIED: Key not found.')

if __name__ == '__main__':
    unittest.main()
