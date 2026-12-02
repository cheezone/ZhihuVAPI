import subprocess
import sys
import unittest
from textwrap import dedent


class OfflineImportTest(unittest.TestCase):
    def test_import_and_account_cache(self):
        subprocess.run([sys.executable, "-c", dedent("""
            from unittest.mock import patch
            with patch("requests.sessions.Session.request") as request:
                import ZhihuVAPI as api
                request.assert_not_called()
            with patch.object(api.zhihu, "json", return_value={}) as fetch:
                assert api.self.name == "未登录用户"
                assert api.self is api.self
                fetch.assert_called_once()
        """)], check=True)

    def test_available_profile(self):
        subprocess.run([sys.executable, "-c", dedent("""
            from unittest.mock import patch
            import ZhihuVAPI as api
            profile = {"id": "sample", "name": "Example", "created_at": 1,
                       "email": "sample@example.com"}
            with patch.object(api.zhihu, "json", return_value=profile) as fetch:
                assert api.self.name == "Example"
                assert api.self.email == profile["email"]
                assert api.config.hash == profile["id"]
                fetch.assert_called_once()
        """)], check=True)
