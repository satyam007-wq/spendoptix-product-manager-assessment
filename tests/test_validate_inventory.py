import tempfile
import unittest
from pathlib import Path

from src.validate_inventory import check_audience, check_inventory


ROOT = Path(__file__).resolve().parents[1]


class InventoryValidationTests(unittest.TestCase):
    def test_repository_inventory_preserves_source_values(self):
        findings = check_inventory(ROOT / "data/raw_inventory.csv", ROOT / "data/cleaned_inventory.csv")
        errors = [finding for finding in findings if finding[0] == "ERROR"]
        self.assertEqual(errors, [])

    def test_audience_income_rounding_is_warning_not_failure(self):
        findings = check_audience(ROOT / "data/audience_split_audit.csv")
        income = [finding for finding in findings if finding[1] == "audience" and "household_income" in finding[2]]
        self.assertEqual(len(income), 1)
        self.assertEqual(income[0][0], "WARN")

    def test_source_mutation_is_detected(self):
        with tempfile.TemporaryDirectory() as directory:
            raw = Path(directory) / "raw.csv"
            clean = Path(directory) / "clean.csv"
            raw.write_text(
                "row,site_or_app,platform,environment,media_type,reach_m,floor_cpm_inr,language\n"
                "1,Publisher,Web,Web,Display,10,20,Hindi\n", encoding="utf-8"
            )
            clean.write_text(
                "source_row,source_label,reach_m_source,floor_cpm_inr_source,languages_source,"
                "languages_normalized_pipe,language_verification_status,language_candidate_pipe,"
                "dv360_status,qa_disposition,environment_normalized,property_or_app_id\n"
                "1,Changed,10,20,Hindi,Hindi,source_only_unverified,,unverified,Review,Web,example.com\n",
                encoding="utf-8"
            )
            findings = check_inventory(raw, clean)
            self.assertTrue(any("source value changed" in finding[2] for finding in findings))


if __name__ == "__main__":
    unittest.main()
