import json
import unittest
from hello_world import app
from hello_world.formater import SUPPORTED
from hello_world.views import moje_imie, msg


class FlaskrTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.app = app.test_client()

    def test_outputs(self):
        rv = self.app.get('/outputs')
        s = str(rv.data)
        ','.join(SUPPORTED) in s

    def test_msg_with_output(self):
        rv = self.app.get('/?output=json')
        parsed = json.loads(rv.data)
        self.assertEqual(parsed['imie'], moje_imie)
        self.assertEqual(parsed['msg'], msg)
