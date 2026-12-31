from pathlib import Path
import re

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright


WORKSPACE_DIR = Path(__file__).resolve().parent
URL_FILE = WORKSPACE_DIR / "url"
DOWNLOAD_DIR = WORKSPACE_DIR / "downloads"
ACTION_TIMEOUT_MS = 15_000


def read_url() -> str:
    for line in URL_FILE.read_text(encoding="utf-8").splitlines():
        key, separator, value = line.partition("=")
        if separator and key.strip().lower() == "url":
            url = value.strip()
            if url.startswith("https://"):
                return url
            break
    raise ValueError(f"No valid HTTPS URL found in {URL_FILE}")


def click_visible_action(page, label: str) -> None:
    name = re.compile(rf"^\s*{re.escape(label)}\s*$", re.IGNORECASE)
    for role in ("button", "menuitem", "link"):
        locator = page.get_by_role(role, name=name)
        for index in range(locator.count()):
            candidate = locator.nth(index)
            if candidate.is_visible():
                candidate.click(timeout=ACTION_TIMEOUT_MS)
                return

    text_matches = page.get_by_text(label, exact=True)
    for index in range(text_matches.count()):
        candidate = text_matches.nth(index)
        if candidate.is_visible():
            candidate.click(timeout=ACTION_TIMEOUT_MS)
            return

    raise RuntimeError(f"Could not find a visible '{label}' control.")


def main() -> None:
    url = read_url()
    DOWNLOAD_DIR.mkdir(exist_ok=True)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        try:
            context = browser.new_context(accept_downloads=True)
            page = context.new_page()
            page.goto(url, wait_until="domcontentloaded")
            input(
                "If sign-in is required, complete it in the browser, "
                "then press Enter here to continue."
            )

            click_visible_action(page, "Export")
            with page.expect_download(timeout=ACTION_TIMEOUT_MS) as download_info:
                click_visible_action(page, "Download CSV")

            download = download_info.value
            filename = Path(download.suggested_filename).name
            if not filename or Path(filename).suffix.lower() != ".csv":
                raise RuntimeError(
                    f"Expected a CSV download, received '{download.suggested_filename}'."
                )

            destination = DOWNLOAD_DIR / filename
            download.save_as(destination)
            print(f"CSV saved to: {destination}")
        except PlaywrightTimeoutError as error:
            raise RuntimeError(
                f"Timed out while interacting with the page at {page.url}. "
                "Check that the page loaded and that the Export / Download CSV "
                "controls are available."
            ) from error
        finally:
            browser.close()


if __name__ == "__main__":
    main()
