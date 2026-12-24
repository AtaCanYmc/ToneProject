import os
import sys
import unittest
from unittest.mock import call, patch

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import main


@patch("main.time.sleep")
@patch("main.connect_to_ble_device")
@patch("main.is_ble_device_connected_sync")
class TestReconnect(unittest.TestCase):

    def assert_clean_exit(self):
        with self.assertRaises(SystemExit) as caught:
            main.main()
        self.assertEqual(caught.exception.code, 0)

    def test_scans_again_after_connection_closes(self, scan, connect, sleep):
        scan.side_effect = [True, False, True]
        connect.side_effect = [True, KeyboardInterrupt]
        self.assert_clean_exit()
        self.assertEqual(scan.call_count, 3)
        self.assertEqual(connect.call_count, 2)
        self.assertEqual(sleep.call_args_list, [
            call(main.RECONNECT_DELAY_SECONDS),
            call(main.SCAN_RETRY_DELAY_SECONDS),
        ])

    def test_failed_connection_waits_before_retry(self, scan, connect, sleep):
        scan.return_value = True
        connect.side_effect = [False, False, KeyboardInterrupt]
        self.assert_clean_exit()
        self.assertEqual(sleep.call_args_list, [call(main.RECONNECT_DELAY_SECONDS)] * 2)

    def test_ctrl_c_during_scan_exits_cleanly(self, scan, connect, sleep):
        scan.side_effect = KeyboardInterrupt
        self.assert_clean_exit()
        connect.assert_not_called()

    def test_ctrl_c_during_reconnect_delay_exits_cleanly(self, scan, connect, sleep):
        scan.return_value = True
        sleep.side_effect = KeyboardInterrupt
        self.assert_clean_exit()
        connect.assert_called_once()


if __name__ == "__main__":
    unittest.main()
