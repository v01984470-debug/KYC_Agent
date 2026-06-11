"""Standalone script to seed pre-built demo cases (no notebook deps required)."""
import json
from datetime import datetime
from pathlib import Path

CASES_DIR = Path(__file__).resolve().parent.parent / "data" / "cases"


def save(case: dict):
    path = CASES_DIR / f"{case['case_id']}.json"
    path.write_text(json.dumps(case, indent=2), encoding="utf-8")
    print(f"Saved {path.name}")


def evidence(agent, title, finding, confidence, etype, source):
    return {
        "agent_name": agent,
        "title": title,
        "finding": finding,
        "confidence": confidence,
        "evidence_type": etype,
        "source": source,
        "timestamp": datetime.now().isoformat(),
    }


def main():
    CASES_DIR.mkdir(parents=True, exist_ok=True)
    if list(CASES_DIR.glob("CASE_*.json")):
        print("Demo cases already exist.")
        return

    save({
        "case_id": "CASE_DEMO_001",
        "case_number": "CASE_001",
        "customer_name": "Emily Catherine Johnson",
        "status": "APPROVED",
        "documents": [
            {"document_type": "PASSPORT", "file_name": "scenario1_passport.png", "file_path": "data/samples/scenario1_passport.png", "extraction_status": "COMPLETED"},
            {"document_type": "UTILITY_BILL", "file_name": "scenario1_utility_bill.png", "file_path": "data/samples/scenario1_utility_bill.png", "extraction_status": "COMPLETED"},
        ],
        "extracted_entities": [
            {"full_name": "Emily Catherine Johnson", "date_of_birth": "1990-03-15", "address": "42 Maple Street, Toronto, ON M5V 2T6, Canada", "nationality": "Canada", "document_number": "AB123456", "document_type": "PASSPORT", "confidence": 92.5},
            {"full_name": "Emily C. Johnson", "address": "42 Maple Street, Toronto, ON M5V 2T6", "document_type": "UTILITY_BILL", "confidence": 85.0},
        ],
        "customer_profile": {"full_name": "Emily Catherine Johnson", "date_of_birth": "1990-03-15", "address": "42 Maple Street, Toronto, ON M5V 2T6, Canada", "nationality": "Canada", "document_number": "AB123456", "occupation": "Software Engineer", "resolved_from": 2},
        "agent_runs": [],
        "evidence": [
            evidence("Document Extraction Agent", "Document Extracted: PASSPORT", "Extracted 6/8 fields from scenario1_passport.png.", 92.5, "EXTRACTION", "Vision Model OCR"),
            evidence("Identity Verification Agent", "Identity VERIFIED", "Name match: 94% | Address match: 100% | DOB: Match | Overall: 96.6%.", 96.6, "VERIFICATION", "Identity Agent"),
            evidence("Compliance Screening Agent", "PEP Clear", "No PEP matches found.", 95.0, "SCREENING", "PEP Database"),
            evidence("Compliance Screening Agent", "Sanctions Clear", "No sanctions matches found.", 95.0, "SCREENING", "Sanctions Database"),
            evidence("Risk Scoring Agent", "Risk Score: 5/100 (LOW)", "Score 5/100. Level: LOW.", 90.0, "RISK", "Risk Scoring Engine"),
            evidence("Decision Agent", "Decision: APPROVE", "Recommendation: APPROVE (Confidence: 95%).", 95.0, "DECISION", "Decision Agent"),
        ],
        "screening_matches": [],
        "adverse_media_hits": [],
        "risk_assessment": {"score": 5, "risk_level": "LOW", "factors": []},
        "decision": {"recommendation": "APPROVE", "confidence": 95.0, "rationale": "Low-risk Canadian customer with clean screening and strong identity verification."},
        "reviews": [],
        "created_at": "2026-06-10T09:15:00",
        "completed_at": "2026-06-10T09:15:42",
    })

    save({
        "case_id": "CASE_DEMO_002",
        "case_number": "CASE_002",
        "customer_name": "Andrei Nikolaevich Petrov",
        "status": "REVIEW_REQUIRED",
        "documents": [{"document_type": "PASSPORT", "file_name": "scenario2_passport.png", "file_path": "data/samples/scenario2_passport.png", "extraction_status": "COMPLETED"}],
        "extracted_entities": [{"full_name": "Andrei Nikolaevich Petrov", "date_of_birth": "1978-11-22", "address": "Ulitsa Tverskaya 15, Moscow, Russia", "nationality": "Russia", "document_number": "RF7891234", "document_type": "PASSPORT", "confidence": 88.0}],
        "customer_profile": {"full_name": "Andrei Nikolaevich Petrov", "date_of_birth": "1978-11-22", "address": "Ulitsa Tverskaya 15, Moscow, Russia", "nationality": "Russia", "document_number": "RF7891234", "occupation": "Import/Export Manager", "resolved_from": 1},
        "agent_runs": [],
        "evidence": [
            evidence("Compliance Screening Agent", "PEP Match Detected", "PEP Screening: 1 potential match. Highest: Andrei Petrovich Volkov (78.3% similarity).", 78.3, "SCREENING", "PEP Database"),
            evidence("Risk Scoring Agent", "Risk Score: 62/100 (MEDIUM)", "Score 62/100. Level: MEDIUM.", 90.0, "RISK", "Risk Scoring Engine"),
            evidence("Decision Agent", "Decision: REVIEW", "Recommendation: REVIEW (Confidence: 50%).", 50.0, "DECISION", "Decision Agent"),
        ],
        "screening_matches": [{"list_type": "PEP", "matched_name": "Andrei Petrovich Volkov", "matched_entry": {"position": "Deputy Minister of Trade", "country": "Russia"}, "similarity_score": 78.3, "match_details": "Name: 78% | Country: Match"}],
        "adverse_media_hits": [],
        "risk_assessment": {"score": 62, "risk_level": "MEDIUM", "factors": [
            {"name": "PEP Match (Potential)", "score_contribution": 15, "description": "Potential match: Andrei Petrovich Volkov (78%)"},
            {"name": "High Risk Country", "score_contribution": 15, "description": "Russia — HIGH risk"},
            {"name": "Missing Documents", "score_contribution": 12, "description": "Fewer than 2 documents provided"},
        ]},
        "decision": {"recommendation": "REVIEW", "confidence": 50.0, "rationale": "PEP proximity, high-risk country, and missing secondary document require manual review."},
        "reviews": [],
        "created_at": "2026-06-10T11:30:00",
        "completed_at": "2026-06-10T11:31:05",
    })

    save({
        "case_id": "CASE_DEMO_003",
        "case_number": "CASE_003",
        "customer_name": "Hassan Ali Al-Rashid",
        "status": "ESCALATED",
        "documents": [
            {"document_type": "PASSPORT", "file_name": "scenario3_passport.png", "file_path": "data/samples/scenario3_passport.png", "extraction_status": "COMPLETED"},
            {"document_type": "UTILITY_BILL", "file_name": "scenario3_utility_bill.png", "file_path": "data/samples/scenario3_utility_bill.png", "extraction_status": "COMPLETED"},
        ],
        "extracted_entities": [
            {"full_name": "Hassan Ali Al-Rashid", "date_of_birth": "1970-06-08", "address": "Block 5, Industrial Area, Karachi, Pakistan", "nationality": "Pakistan", "document_number": "PK4567890", "document_type": "PASSPORT", "confidence": 82.0},
            {"full_name": "Hassan A. Al-Rashid", "address": "Block 5, Industrial Area, Karachi", "document_type": "UTILITY_BILL", "confidence": 75.0},
        ],
        "customer_profile": {"full_name": "Hassan Ali Al-Rashid", "date_of_birth": "1970-06-08", "address": "Block 5, Industrial Area, Karachi, Pakistan", "nationality": "Pakistan", "document_number": "PK4567890", "occupation": "Money Exchange Dealer", "resolved_from": 2},
        "agent_runs": [],
        "evidence": [
            evidence("Compliance Screening Agent", "Sanctions Match Detected", "Sanctions Screening: 1 potential match. Highest: Hassan Al-Rashidi (81.5% similarity). Program: OFAC SDN.", 81.5, "SCREENING", "Sanctions Database"),
            evidence("Adverse Media Agent", "Adverse Media: 1 Hit(s)", "1 potential adverse media match. Category: MONEY_LAUNDERING. Severity: HIGH.", 79.0, "ADVERSE_MEDIA", "Adverse Media Database + LLM"),
            evidence("Risk Scoring Agent", "Risk Score: 88/100 (HIGH)", "Score 88/100. Level: HIGH.", 90.0, "RISK", "Risk Scoring Engine"),
            evidence("Decision Agent", "Decision: ESCALATE", "Recommendation: ESCALATE (Confidence: 88%).", 88.0, "DECISION", "Decision Agent"),
        ],
        "screening_matches": [{"list_type": "SANCTIONS", "matched_name": "Hassan Al-Rashidi", "matched_entry": {"sanction_program": "OFAC SDN", "country": "Pakistan", "reason": "Terrorism Financing"}, "similarity_score": 81.5, "match_details": "Name: 82% | Country: Match"}],
        "adverse_media_hits": [{"headline": "Pakistani Money Exchange Network Linked to Terrorism Financing", "source": "Reuters", "date": "2024-03-15", "category": "MONEY_LAUNDERING", "severity": "HIGH", "relevance_score": 79.0, "summary": "Investigation reveals network of money exchange dealers in Karachi linked to illicit financial flows."}],
        "risk_assessment": {"score": 88, "risk_level": "HIGH", "factors": [
            {"name": "Sanctions Match (Potential)", "score_contribution": 20, "description": "Potential match: Hassan Al-Rashidi (81.5%)"},
            {"name": "Adverse Media (HIGH)", "score_contribution": 15, "description": "1 media hit — MONEY_LAUNDERING"},
            {"name": "High Risk Country", "score_contribution": 15, "description": "Pakistan — HIGH risk"},
        ]},
        "decision": {"recommendation": "ESCALATE", "confidence": 88.0, "rationale": "Potential sanctions match, adverse media, and high-risk occupation require immediate senior review."},
        "reviews": [],
        "created_at": "2026-06-10T14:00:00",
        "completed_at": "2026-06-10T14:01:15",
    })


if __name__ == "__main__":
    main()
