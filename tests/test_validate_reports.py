from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import validate_reports as validator


def valid_report(status="draft"):
    return f"""---
title: "Campaign targeting France"
report_id: "campaign-france"
date: "2025-01-15"
tlp: "TLP:CLEAR"
confidence: "medium"
status: "{status}"
---
# Campaign targeting France

## Résumé exécutif
Résumé documenté.

## Identification
Identification documentée.

## Chronologie
Chronologie documentée.

## Ciblage de la France
Ciblage documenté.

## Techniques et procédures
Techniques documentées.

## Indicateurs
Indicateurs documentés.

## Recommandations
Recommandations documentées.

## Sources
[Source publique](https://www.cert.ssi.gouv.fr/)

## Limites et niveau de confiance
Limites documentées.

## Historique des révisions
Révision documentée.
"""


class ReportValidationTests(unittest.TestCase):
    def test_valid_report(self):
        errors = validator.validate_report(Path("campaign-france.md"), valid_report())
        self.assertEqual(errors, [])

    def test_front_matter_is_required(self):
        errors = validator.validate_report(Path("campaign-france.md"), "# Rapport")
        self.assertTrue(any("front matter" in error for error in errors))

    def test_required_metadata_is_enforced(self):
        text = valid_report().replace('confidence: "medium"', 'confidence: ""')
        errors = validator.validate_report(Path("campaign-france.md"), text)
        self.assertTrue(any("confidence" in error for error in errors))

    def test_invalid_date_and_tlp_are_rejected(self):
        text = valid_report().replace('date: "2025-01-15"', 'date: "15/01/2025"')
        text = text.replace('tlp: "TLP:CLEAR"', 'tlp: "PUBLIC"')
        errors = validator.validate_report(Path("campaign-france.md"), text)
        self.assertTrue(any("date" in error for error in errors))
        self.assertTrue(any("tlp" in error for error in errors))

    def test_missing_and_empty_sections_are_rejected(self):
        missing = valid_report().replace("## Chronologie\nChronologie documentée.\n\n", "")
        empty = valid_report().replace("Chronologie documentée.", "")
        missing_errors = validator.validate_report(Path("campaign-france.md"), missing)
        empty_errors = validator.validate_report(Path("campaign-france.md"), empty)
        self.assertTrue(any("Missing section: Chronologie" in error for error in missing_errors))
        self.assertTrue(any("Empty section: Chronologie" in error for error in empty_errors))

    def test_sources_require_an_https_markdown_link(self):
        text = valid_report().replace(
            "[Source publique](https://www.cert.ssi.gouv.fr/)", "https://example.org/source"
        )
        errors = validator.validate_report(Path("campaign-france.md"), text)
        self.assertTrue(any("Markdown HTTPS link" in error for error in errors))

    def test_filename_must_match_report_id(self):
        errors = validator.validate_report(Path("another-name.md"), valid_report())
        self.assertTrue(any("Filename must match report_id" in error for error in errors))

    def test_published_report_rejects_placeholders(self):
        published = valid_report(status="published").replace("Résumé documenté.", "TODO")
        draft = valid_report(status="draft").replace("Résumé documenté.", "TODO")
        published_errors = validator.validate_report(Path("campaign-france.md"), published)
        draft_errors = validator.validate_report(Path("campaign-france.md"), draft)
        self.assertTrue(any("placeholders" in error for error in published_errors))
        self.assertFalse(any("placeholders" in error for error in draft_errors))

    def test_in_review_report_rejects_placeholders(self):
        text = valid_report(status="in_review").replace("Résumé documenté.", "TODO")
        errors = validator.validate_report(Path("campaign-france.md"), text)
        self.assertTrue(any("in review or published" in error for error in errors))

    def test_non_clear_tlp_is_rejected(self):
        text = valid_report().replace('tlp: "TLP:CLEAR"', 'tlp: "TLP:GREEN"')
        errors = validator.validate_report(Path("campaign-france.md"), text)
        self.assertTrue(any("public repository must use TLP:CLEAR" in error for error in errors))

    def test_published_report_rejects_example_sources(self):
        text = valid_report(status="published").replace(
            "https://www.cert.ssi.gouv.fr/", "https://example.org/source"
        )
        errors = validator.validate_report(Path("campaign-france.md"), text)
        self.assertTrue(any("placeholders" in error for error in errors))

    def test_duplicate_report_ids_are_rejected(self):
        reports = [
            (Path("2025/campaign-france.md"), valid_report()),
            (Path("2026/campaign-france.md"), valid_report()),
        ]
        errors = validator.validate_report_set(reports)
        self.assertTrue(any("Duplicate report_id" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
