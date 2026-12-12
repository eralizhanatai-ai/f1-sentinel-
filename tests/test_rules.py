from sentinel.fim import get_file_severity 
from sentinel.models import Severity
from sentinel.processes import get_severity
from sentinel.access import is_allowed, get_role

def test_exe_file_is_high():
    assert get_file_severity("virus.exe") == Severity.HIGH


def test_py_file_is_info():
    assert get_file_severity("file.py") == Severity.INFO


def test_exe_file_is_critical():
    assert get_severity("mimikatz.exe") == Severity.CRITICAL


def test_exe_file_is_info():
    assert get_severity("chrome.exe") == Severity.INFO


def test_ceo_can_access_vip():
    assert is_allowed("Fred", "C:/vip/a")


def test_engineer_cant_access_vip():
    assert not is_allowed("erali", "C:/vip/a")


def test_charles_role():
    assert get_role("Charles") == "driver"
