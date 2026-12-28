import pytest


@pytest.mark.ui
def test_autorization_fixture(authorized_page):
    assert "/ws/" in authorized_page.current_url
