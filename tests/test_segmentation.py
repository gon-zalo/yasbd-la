import pytest
from yasbd import BoundaryDetector

from tests.test_data import latin


@pytest.mark.parametrize("text", latin.TEST_DATA)
def test_segmentation(text):
    detector = BoundaryDetector(lang="la", external_lang_packs=["yasbd_la"])
    assert list(detector.segment(text.replace("|", ""))) == [
        part.strip() for part in text.split("|")
    ]
