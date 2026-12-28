"""Run: python -m unittest test_agents"""
import json, unittest
from run_pipeline import process, HERE
from safeguards import AuditLog
from rules import WARNING_SIGNS, find

class AgentTests(unittest.TestCase):
    def setUp(self):
        self.log = AuditLog()
        cases = json.loads((HERE / "samples" / "referrals.json").read_text())
        self.r = {c["case_id"]: process(c, self.log) for c in cases}

    def test_missing_document_and_alerts(self):
        self.assertEqual(self.r["SYN-001"]["missing"], ["face_to_face_note"])
        self.assertEqual({a["sign"] for a in self.r["SYN-001"]["alerts"]}, {"Low oxygen", "Possible DVT"})

    def test_negation_is_not_flagged(self):
        self.assertEqual(self.r["SYN-002"]["alerts"], [])
        self.assertEqual(find(WARNING_SIGNS, "Denies chest pain."), {})

    def test_urgent_referral_goes_first(self):
        self.assertTrue(self.r["SYN-003"]["tasks"][0]["task"].startswith("URGENT"))

    def test_audit_log_has_no_patient_text(self):
        self.assertEqual(len(self.log.entries), 12)
        self.assertNotIn("insulin", json.dumps(self.log.entries))

if __name__ == "__main__":
    unittest.main()
