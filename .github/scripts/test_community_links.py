import unittest

from update_profile import community_links


class CommunityLinksTests(unittest.TestCase):
    def test_only_open_unclaimed_issues(self):
        def get(url):
            if "/releases?" in url:
                return []
            base = dict(number=1, state="open", title="Skip this")
            return [dict(base, **change) for change in (
                {"state": "closed"}, {"assignees": ["a"]}, {"assignee": "a"},
                {"locked": True}, {"pull_request": {}}, {"number": 2, "title": "Try | this"},
            )]
        rows = community_links(get)
        self.assertNotIn("Skip this", rows)
        self.assertEqual(rows.count("Try this"), 3)
        self.assertEqual(rows.count("/issues/2)"), 3)

    def test_unavailable_issues_keep_release_links(self):
        def get(url):
            if "/issues?" in url:
                raise OSError("offline")
            return [dict(draft=False, prerelease=False, published_at="2026-01-01", tag_name="v1")]
        rows = community_links(get)
        self.assertEqual(rows.count("no%3Aassignee"), 3)
        self.assertEqual(rows.count("/releases/latest"), 3)
