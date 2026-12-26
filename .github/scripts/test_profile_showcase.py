import unittest
from update_profile import milestones


class ShowcaseTests(unittest.TestCase):
    def test_distinct_projects_by_merge_date(self):
        def pr(repo, day):
            return dict(title="Change", number=day or 1, repository_url="https://api.github.com/repos/org/" + repo,
                        pull_request={"merged_at": f"2026-01-{day:02d}" if day else None})
        result = milestones([pr("a", 1), pr("A", 5), pr("b", 3), pr("c", 2), pr("d", 1), pr("e", None)])
        self.assertEqual(result.count("/pull/"), 3)
        self.assertLess(result.index("/A/pull/5"), result.index("/b/pull/3"))
        self.assertIn("/c/pull/2", result)
        self.assertEqual(milestones([pr("e", None)]), "")
