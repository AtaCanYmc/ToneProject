import unittest
from unittest.mock import patch, MagicMock
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import bluetooth_utils
from bluetooth_utils import handle_notification, find_notify_uuid


class TestBluetoothUtils(unittest.TestCase):

    def setUp(self):
        self.mock_characteristic = MagicMock()
        self.mock_characteristic.uuid = "abcdefab-1234-1234-1234-abcdefabcdef"

    @patch("bluetooth_utils.set_volume_mac")
    @patch("bluetooth_utils.operating_system", "Darwin")
    def test_handle_notification_valid_volume(self, mock_set_vol):
        payload = b'{"mode": "Volume", "value": "78"}'
        handle_notification(self.mock_characteristic, payload)
        mock_set_vol.assert_called_once_with(78)

    @patch("bluetooth_utils.set_volume_mac")
    @patch("bluetooth_utils.operating_system", "Darwin")
    def test_handle_notification_clamps_value(self, mock_set_vol):
        payload = b'{"mode": "Volume", "value": "180"}'
        handle_notification(self.mock_characteristic, payload)
        mock_set_vol.assert_called_once_with(100)

    @patch("bluetooth_utils.set_volume_mac")
    @patch("bluetooth_utils.operating_system", "Darwin")
    def test_handle_notification_eq_mode_does_not_alter_master_volume(self, mock_set_vol):
        # Bass mode update should not trigger set_volume_mac
        payload = b'{"mode": "Bass", "value": "45"}'
        handle_notification(self.mock_characteristic, payload)
        mock_set_vol.assert_not_called()

    @patch("bluetooth_utils.set_volume_mac")
    def test_handle_notification_malformed_json_graceful(self, mock_set_vol):
        payload = b'{"mode": "Volume", broken'
        # Should catch error without raising
        handle_notification(self.mock_characteristic, payload)
        mock_set_vol.assert_not_called()

    @patch("bluetooth_utils.set_volume_mac")
    def test_handle_notification_empty_data(self, mock_set_vol):
        handle_notification(self.mock_characteristic, b"")
        mock_set_vol.assert_not_called()

    @patch("bluetooth_utils.set_volume_mac")
    def test_handle_notification_missing_value_key(self, mock_set_vol):
        payload = b'{"mode": "Volume"}'
        handle_notification(self.mock_characteristic, payload)
        mock_set_vol.assert_not_called()

    def test_find_notify_uuid(self):
        char_write = MagicMock()
        char_write.properties = ["write"]

        char_notify = MagicMock()
        char_notify.properties = ["read", "notify"]

        service = MagicMock()
        service.characteristics = [char_write, char_notify]

        found = find_notify_uuid([service])
        self.assertEqual(found, char_notify)


class FakeClient:
    """Stands in for BleakClient. The connection closes right after setup."""

    connect_error = None
    writes = []

    def __init__(self, address):
        self.is_connected = True
        characteristic = MagicMock(properties=["read", "write", "notify"])
        self.services = [MagicMock(characteristics=[characteristic])]

    async def __aenter__(self):
        if self.connect_error:
            raise self.connect_error
        return self

    async def __aexit__(self, *exc):
        return False

    async def write_gatt_char(self, characteristic, data):
        self.writes.append(data)

    async def start_notify(self, characteristic, callback):
        self.is_connected = False


@patch("bluetooth_utils.get_volume_data_as_int", return_value=65)
class TestConnectionLifecycle(unittest.TestCase):

    def setUp(self):
        self.device = MagicMock(address="AA:BB")
        self.device.name = "Tone Equalizer"
        bluetooth_utils.tone_device = None
        self.addCleanup(setattr, bluetooth_utils, "tone_device", None)

    def connect(self, **client_attributes):
        client = type("Client", (FakeClient,), {"writes": [], **client_attributes})
        self.assertTrue(bluetooth_utils.save_ble_device_nearby(self.device))
        with patch("bluetooth_utils.BleakClient", client):
            return bluetooth_utils.connect_to_ble_device(), client

    def test_device_can_be_found_again_after_connection_closes(self, _):
        result, client = self.connect()
        self.assertTrue(result)
        self.assertEqual(client.writes, [b"vol:65"])
        self.assertIsNone(bluetooth_utils.tone_device)
        self.assertTrue(bluetooth_utils.save_ble_device_nearby(self.device))

    def test_device_can_be_found_again_after_connection_error(self, _):
        result, _client = self.connect(connect_error=OSError("unreachable"))
        self.assertFalse(result)
        self.assertTrue(bluetooth_utils.save_ble_device_nearby(self.device))

    def test_keyboard_interrupt_is_not_swallowed(self, _):
        with self.assertRaises(KeyboardInterrupt):
            self.connect(connect_error=KeyboardInterrupt())


if __name__ == "__main__":
    unittest.main()
