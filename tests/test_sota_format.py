"""Offline regression tests for SOTA message formatting."""

import unittest
from types import SimpleNamespace

from test_sota_validation import Field, load_message_builder


class TestSOTAFormat(unittest.TestCase):

    def test_existing_gateway_format(self):
        page = SimpleNamespace(
            combo=Field("SOTA Spot"),
            tocall=Field("APRS2SOTA"),
            sotaref=Field("W1/AA-001"),
            sotafreq=Field("7.032"),
            sotaMode=Field("CW"),
            sotaNote=Field("OFFLINE ONLY"),
            controller=SimpleNamespace(seq=1),
        )

        message = load_message_builder()(page)

        self.assertEqual(
            message,
            "@APRSIS CMD :APRS2SOTA:"
            "W1/AA-001;7.032;CW OFFLINE ONLY{01}"
        )

        self.assertEqual(page.controller.seq, 2)


if __name__ == "__main__":
    unittest.main()
