from types import MappingProxyType

from sec_edgar_downloader import Downloader
from sec_edgar_downloader._constants import STANDARD_HEADERS, SUPPORTED_FORMS


def test_module_constants_are_immutable():
    assert isinstance(STANDARD_HEADERS, MappingProxyType)
    assert isinstance(SUPPORTED_FORMS, frozenset)
    assert dict(STANDARD_HEADERS) == {"Accept-Encoding": "gzip, deflate"}
    assert "10-K" in SUPPORTED_FORMS
    assert Downloader.supported_forms == sorted(SUPPORTED_FORMS)
