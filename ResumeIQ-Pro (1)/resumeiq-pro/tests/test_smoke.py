"""Smoke tests: run with `python -m unittest discover -s tests`."""
import io
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("USE_SBERT", "0")

from app import app  # noqa: E402

SAMPLE = os.path.join(os.path.dirname(__file__), "..", "sample", "sample_resume.txt")


class SmokeTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        with open(SAMPLE, encoding="utf-8") as fh:
            self.text = fh.read()

    def test_index_and_health(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        self.assertEqual(self.client.get("/health").get_json()["status"], "ok")

    def test_analyze_text(self):
        r = self.client.post("/api/analyze", data={"resume_text": self.text, "target_role": "AI Engineer"})
        d = r.get_json()
        self.assertTrue(d["ok"])
        self.assertTrue(0 <= d["ats"]["score"] <= 100)
        self.assertEqual(d["target_role"], "AI Engineer")
        self.assertIn("Docker", [m["name"] for m in d["skills"]["missing"]])

    def test_analyze_txt_upload(self):
        data = {"resume": (io.BytesIO(self.text.encode()), "resume.txt")}
        self.assertTrue(self.client.post("/api/analyze", data=data).get_json()["ok"])

    def test_rejects_bad_input(self):
        self.assertEqual(self.client.post("/api/analyze", data={"resume_text": "short"}).status_code, 400)
        bad = {"resume": (io.BytesIO(b"x" * 500), "evil.exe")}
        self.assertEqual(self.client.post("/api/analyze", data=bad).status_code, 400)

    def test_improve_and_download(self):
        d = self.client.post("/api/analyze", data={"resume_text": self.text}).get_json()
        imp = self.client.post("/api/improve", json=d).get_json()
        self.assertTrue(imp["ok"])
        self.assertTrue(imp["suggestions"])
        dl = self.client.post("/api/download", json=d)
        self.assertEqual(dl.status_code, 200)
        self.assertTrue(dl.data.startswith(b"PK"))  # docx is a zip


if __name__ == "__main__":
    unittest.main()
