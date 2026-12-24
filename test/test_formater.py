import unittest
import json
from hello_world.formater import (
    plain_text,
    plain_text_upper_case,
    plain_text_lower_case,
    format_to_json,
    format_to_xml,
    get_formatted,
    PLAIN,
    PLAIN_UP,
    PLAIN_LO,
    JSON,
    XML,
)


class TestFormater(unittest.TestCase):
    def test_plain_text(self):
        self.assertEqual(plain_text("Hello", "Olaf"), "Olaf Hello")

    def test_plain_uppercase(self):
        r = plain_text_upper_case("wwww", "EEEMSG")
        name = r.split(" ")[0]
        msg = r.split(" ")[1]
        self.assertTrue(name.isupper())
        self.assertTrue(msg.isupper())

    def test_plain_lowercase(self):
        r = plain_text_lower_case("WWWW", "EEEMSG")
        name = r.split(" ")[0]
        msg = r.split(" ")[1]
        self.assertTrue(name.islower())
        self.assertTrue(msg.islower())

    def test_format_to_json(self):
        r = format_to_json("Hello World!", "Olaf")
        data = json.loads(r)
        self.assertEqual(data["imie"], "Olaf")
        self.assertEqual(data["msg"], "Hello World!")

    def test_format_to_xml(self):
        r = format_to_xml("Hello World!", "Natalia")
        expected = (
            "<greetings>\n"
            "  <name>Natalia</name>\n"
            "  <msg>Hello World!</msg>\n"
            "</greetings>"
        )
        self.assertEqual(r, expected)

    def test_get_formatted(self):
        self.assertEqual(get_formatted("Hi", "Olaf", PLAIN), "Olaf Hi")
        self.assertEqual(get_formatted("Hi", "Olaf", PLAIN_UP), "OLAF HI")
        self.assertEqual(get_formatted("Hi", "Olaf", PLAIN_LO), "olaf hi")
        self.assertEqual(
            json.loads(get_formatted("Hi", "Olaf", JSON)),
            {"imie": "Olaf", "msg": "Hi"},
        )
<<<<<<< HEAD
        self.assertIn("<name>Olaf</name>", get_formatted("Hi", "Olaf", XML))

=======
        self.assertIn("<name>Olaf</name>", get_formatted("Hi", "Olaf", XML))
>>>>>>> parent of 6423f2c (dalsze poprawki formatera)
