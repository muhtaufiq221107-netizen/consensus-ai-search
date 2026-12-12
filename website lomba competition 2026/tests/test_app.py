import os
import tempfile
import unittest

from app import create_app


class ConsensusAppTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self.tmp_dir.name, "test_consensus.db")
        self.app = create_app(db_path=self.db_path)
        self.client = self.app.test_client()

    def tearDown(self):
        self.tmp_dir.cleanup()

    def test_health_and_home_page(self):
        res_home = self.client.get("/")
        self.assertEqual(res_home.status_code, 200)
        self.assertIn(b"Consensus AI", res_home.data)

        res_health = self.client.get("/api/health")
        self.assertEqual(res_health.status_code, 200)
        self.assertEqual(res_health.get_json()["status"], "ok")

    def test_live_search_english_and_indonesian(self):
        res = self.client.post("/api/search", json={
            "query": "Does creatine improve cognitive function?",
            "mode": "pro",
            "lang": "id",
        })
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertGreater(data["total_results"], 0)
        self.assertTrue(data["show_meter"])
        self.assertIsNotNone(data["ai_synthesis"])
        self.assertIn("summary", data["ai_synthesis"])
        first_paper = data["papers"][0]
        self.assertIn("title", first_paper)
        self.assertIn("takeaway", first_paper)
        self.assertIn("study_type", first_paper)

        # Indonesian query translation + search
        res_id = self.client.post("/api/search", json={
            "query": "Apakah kurang tidur mempengaruhi memori?",
            "mode": "pro",
            "lang": "id",
        })
        self.assertEqual(res_id.status_code, 200)
        data_id = res_id.get_json()
        self.assertTrue(data_id["was_translated"])
        self.assertGreater(data_id["total_results"], 0)

        # Copilot chat grounded in papers
        res_chat = self.client.post("/api/chat", json={
            "question": "Apa kesimpulan dan metodologinya?",
            "papers": data["papers"][:5],
            "lang": "id",
        })
        self.assertEqual(res_chat.status_code, 200)
        self.assertTrue(len(res_chat.get_json()["answer"]) > 20)

        # Related papers
        res_rel = self.client.post("/api/paper/related", json={
            "openalex_id": first_paper.get("openalex_id", ""),
            "title": first_paper["title"],
        })
        self.assertEqual(res_rel.status_code, 200)
        self.assertIsInstance(res_rel.get_json()["papers"], list)

        # Exports (CSV, BibTeX, Markdown, PDF)
        for fmt, magic in [("csv", None), ("bib", b"@article"), ("md", b"# Literature Review"), ("pdf", b"%PDF")]:
            exp = self.client.post(f"/api/export/{fmt}", json={
                "query": data["query"],
                "synthesis": data["ai_synthesis"],
                "papers": data["papers"][:5],
            })
            self.assertEqual(exp.status_code, 200, f"Export failed for {fmt}")
            if magic:
                self.assertIn(magic, exp.data[:100])

    def test_lists_saved_papers_history_and_settings(self):
        # Create list
        res_list = self.client.post("/api/lists", json={"name": "Skripsi Neurosains", "description": "Bab 2"})
        self.assertEqual(res_list.status_code, 201)
        list_id = res_list.get_json()["list"]["id"]

        # Save paper
        sample_paper = {
            "id": "W123456",
            "title": "Creatine Supplementation and Cognitive Performance",
            "authors": ["Jane Doe", "John Smith"],
            "year": 2024,
            "journal": "Journal of Neuroscience",
            "study_type": "RCT",
            "citation_count": 42,
            "doi": "10.1000/test",
            "url": "https://doi.org/10.1000/test",
            "takeaway": "Creatine improved working memory.",
        }
        res_save = self.client.post("/api/saved", json={"list_id": list_id, "paper": sample_paper, "note": "Referensi utama"})
        self.assertEqual(res_save.status_code, 201)
        saved_id = res_save.get_json()["saved"]["id"]

        # Update note
        res_patch = self.client.patch(f"/api/saved/{saved_id}", json={"note": "Sudah dikutip di Bab 2"})
        self.assertEqual(res_patch.status_code, 200)

        # Fetch saved
        res_get_saved = self.client.get(f"/api/saved?list_id={list_id}")
        self.assertEqual(res_get_saved.status_code, 200)
        items = res_get_saved.get_json()["items"]
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["note"], "Sudah dikutip di Bab 2")

        # Settings
        res_set = self.client.post("/api/settings", json={"lang": "en", "theme": "dark"})
        self.assertEqual(res_set.status_code, 200)
        self.assertEqual(res_set.get_json()["theme"], "dark")

        # History clear
        res_hist = self.client.get("/api/history")
        self.assertEqual(res_hist.status_code, 200)
        self.client.delete("/api/history")


if __name__ == "__main__":
    unittest.main()
