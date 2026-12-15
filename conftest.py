import os
import re
from pathlib import Path

import pytest
import pytest_html
from config import BASE_URL
from playwright.sync_api import sync_playwright


RECORDED_PAGES_KEY = pytest.StashKey()


def _videos_dir(config):
    report_path = config.getoption("htmlpath")
    report_dir = (
        Path(report_path).expanduser().resolve().parent
        if report_path
        else Path.cwd()
    )
    return report_dir / "videos"


@pytest.fixture(scope="session")
def playwright_browser():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        yield browser
        browser.close()


@pytest.fixture
def page(request, playwright_browser):
    videos_dir = _videos_dir(request.config)
    videos_dir.mkdir(exist_ok=True)

    context = playwright_browser.new_context(
        ignore_https_errors=True,
        record_video_dir=str(videos_dir),
    )
    recorded_pages = []
    context.on("page", lambda new_page: recorded_pages.append(new_page))
    request.node.stash[RECORDED_PAGES_KEY] = recorded_pages

    try:
        page = context.new_page()
        page.goto(BASE_URL)
        page.wait_for_load_state("load")
        yield page
    finally:
        if not context.is_closed():
            context.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return

    extras = getattr(report, "extras", [])
    page = item.funcargs.get("page")

    if page:
        if report.failed:
            screenshots_dir = Path("screenshots")
            screenshots_dir.mkdir(exist_ok=True)

            file_name = screenshots_dir / f"{item.name}.png"
            page.screenshot(path=str(file_name))
            extras.append(pytest_html.extras.image(str(file_name)))

        recordings = [
            (page_number, recorded_page.video)
            for page_number, recorded_page in enumerate(
                item.stash[RECORDED_PAGES_KEY], start=1
            )
            if recorded_page.video is not None
        ]
        page.context.close()

        for page_number, video in recordings:
            source_path = Path(video.path()).resolve()
            safe_name = re.sub(r"[^A-Za-z0-9._-]+", "_", item.nodeid).strip("._")
            recording_name = f"{safe_name[:170] or 'test'}_page_{page_number}.webm"
            recording_path = _videos_dir(item.config) / recording_name
            if source_path != recording_path:
                source_path.replace(recording_path)

            report_dir = _videos_dir(item.config).parent
            video_reference = os.path.relpath(recording_path, report_dir).replace(
                os.sep, "/"
            )
            extras.append(
                pytest_html.extras.video(
                    video_reference,
                    name=f"{item.name} page {page_number} recording",
                    mime_type="video/webm",
                    extension="webm",
                )
            )

    report.extras = extras
