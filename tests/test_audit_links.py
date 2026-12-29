from __future__ import annotations

from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.error import HTTPError
import unittest
from unittest.mock import patch

from scripts.audit_links import check_url, collect_urls, load_entries


class LinkAuditTests(unittest.TestCase):
    def test_collect_urls_covers_papers_and_code(self) -> None:
        urls = collect_urls(load_entries())
        usage_types = {usage["type"] for usages in urls.values() for usage in usages}
        self.assertIn("paper", usage_types)
        self.assertIn("code", usage_types)
        self.assertTrue(all(url.startswith("https://") for url in urls))

    def test_collect_urls_tracks_venue_usage_separately(self) -> None:
        url = "https://example.com/proceedings/paper"
        urls = collect_urls([{"id": "paper-1", "paper": url, "venue_url": url}])
        self.assertCountEqual(
            [{"entry_id": "paper-1", "type": kind} for kind in ("paper", "venue_url")],
            urls[url],
        )

    def test_catalog_and_document_links_share_one_audit(self) -> None:
        url = "https://example.com/paper"
        with TemporaryDirectory() as directory:
            page = Path(directory) / "README.md"
            page.write_text(
                f"[![Paper](https://example.com/badge)]({url}) [again]({url}) [local](README.md)\n"
                "[Table](https://example.com/report.pdf#page=10)\n"
                "  url = {https://example.com/repo}\n",
                encoding="utf-8",
            )
            urls = collect_urls([{"id": "paper-1", "paper": url}], [page])
        self.assertEqual({url, "https://example.com/badge", "https://example.com/report.pdf#page=10",
                          "https://example.com/repo"}, set(urls))
        self.assertEqual(2, len(urls[url]))
        self.assertIn({"document": "README.md", "type": "markdown"}, urls[url])

    @patch("scripts.audit_links._request")
    def test_openreview_challenge_is_unknown_even_with_http_200(self, request) -> None:
        url = "https://openreview.net/forum?id=example"
        for target in ("https://openreview.net/challenge?redirect=/forum", "/challenge"):
            with self.subTest(target=target):
                request.return_value = (200, target)
                result = check_url(url, retries=0)
                self.assertEqual("unknown", result["status"])
                self.assertEqual(200, result["http_status"])
                self.assertEqual(target, result["final_url"])
                self.assertIn("browser verification", result["error"])

    @patch("scripts.audit_links._request")
    def test_other_redirects_still_count_as_redirects(self, request) -> None:
        url = "https://example.com/paper"
        for target in ("https://example.com/challenge", "https://openreview.net/forum?id=example"):
            with self.subTest(target=target):
                request.return_value = (200, target)
                self.assertEqual("redirect", check_url(url, retries=0)["status"])

    @patch("scripts.audit_links._request")
    def test_head_404_is_confirmed_with_get(self, request) -> None:
        url = "https://example.com/paper"
        head_error = HTTPError(url, 404, "Not Found", {}, BytesIO())
        request.side_effect = [
            head_error,
            (200, url),
        ]
        result = check_url(url, retries=0)
        request.side_effect = None
        head_error.close()
        self.assertEqual("ok", result["status"])
        self.assertEqual("not-applicable", result["github_archive_status"])
        self.assertEqual(["HEAD", "GET"], [call.args[1] for call in request.call_args_list])

    @patch("scripts.audit_links._request")
    def test_openreview_get_challenge_after_head_error_is_unknown(self, request) -> None:
        url = "https://openreview.net/forum?id=example"
        with HTTPError(url, 403, "Forbidden", {}, BytesIO()) as head_error:
            request.side_effect = [head_error, (200, "https://openreview.net/challenge")]
            result = check_url(url, retries=0)
        self.assertEqual("unknown", result["status"])
        self.assertEqual(["HEAD", "GET"], [call.args[1] for call in request.call_args_list])

    @patch("scripts.audit_links._github_archived", return_value=None)
    @patch("scripts.audit_links._request")
    def test_github_archive_api_failure_remains_unknown(self, request, archived) -> None:
        url = "https://github.com/example/project"
        request.return_value = (200, url)
        result = check_url(url, retries=0)
        self.assertEqual("ok", result["status"])
        self.assertEqual("unknown", result["github_archive_status"])
        archived.assert_called_once()

    @patch("scripts.audit_links._github_archived", return_value=True)
    @patch("scripts.audit_links._request")
    def test_archived_code_remains_accessible(self, request, archived) -> None:
        url = "https://github.com/example/project"
        urls = collect_urls([{"id": "paper-1", "code": url, "code_status": "archived"}])
        self.assertIn(url, urls)
        request.return_value = (200, url)
        result = check_url(url, retries=0)
        self.assertEqual("archived", result["status"])
        self.assertEqual("yes", result["github_archive_status"])
        archived.assert_called_once()


if __name__ == "__main__":
    unittest.main()
