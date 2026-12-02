"""Offline regression tests for the JS8Call TCP API."""

import json
import unittest
from unittest.mock import MagicMock, patch

from js8callAPIsupport import js8CallTCPAPICalls


class TestTCPAPI(unittest.TestCase):

    def test_prepare_message(self):
        """Preparing text must not issue a transmit command."""

        fake_socket = MagicMock()
        fake_socket.__enter__.return_value = fake_socket

        with patch(
            "socket.create_connection",
            return_value=fake_socket
        ) as connect:

            api = js8CallTCPAPICalls("127.0.0.1", 2447)
            api.sendMessage(
                "TX.SET_TEXT",
                "OFFLINE REGRESSION TEST"
            )

        connect.assert_called_once_with(
            ("127.0.0.1", 2447),
            timeout=5.0
        )

        raw = fake_socket.sendall.call_args.args[0]

        self.assertTrue(raw.endswith(b"\n"))

        message = json.loads(raw)

        self.assertEqual(
            message["type"],
            "TX.SET_TEXT"
        )

        self.assertEqual(
            message["value"],
            "OFFLINE REGRESSION TEST"
        )

        self.assertIn("_ID", message["params"])


if __name__ == "__main__":
    unittest.main()
