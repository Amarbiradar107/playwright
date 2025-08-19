import pytest
from playwright.sync_api import Page


@pytest.fixture()
def setup(page:Page):
    page.goto("https://tutorialsninja.com/demo/index.php?route=common/home")
    yield page
    page.close()
