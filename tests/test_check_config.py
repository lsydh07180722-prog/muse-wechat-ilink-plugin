import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from check_config import check

GOOD = {
    "data_dir": "~/workspace/wechat-bridge/data",
    "poll_interval_seconds": 5,
    "owner_binding_window_seconds": 600,
    "allowlist_only": True,
}


def test_good_config_passes():
    assert check(GOOD) == []


def test_secret_key_rejected():
    assert check({**GOOD, "api_key": "x"})


def test_allowlist_mandatory():
    assert check({**GOOD, "allowlist_only": False})


def test_poll_range():
    assert check({**GOOD, "poll_interval_seconds": 0})
