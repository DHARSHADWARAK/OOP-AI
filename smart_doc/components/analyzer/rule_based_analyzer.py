from .base_analyzer import Analyzer

class RuleBasedAnalyzer(Analyzer):
    """
    Analyzer using simple rule-based logic.
    """

    def analyze(self, structured_data: dict):
        text = structured_data.get("raw_text", "").lower()
        tokens = structured_data.get("tokens", [])

        entities = {}

        # Extract entities from parser output
        if structured_data.get("amounts"):
            entities["amount"] = structured_data["amounts"][0]

        if structured_data.get("dates"):
            entities["date"] = structured_data["dates"][0]

        if structured_data.get("ids"):
            entities["id"] = structured_data["ids"][0]

        # Basic intent hints (NOT final decision)
        if "invoice" in text:
            doc_type = "invoice"
        elif "resume" in text or "skills" in text:
            doc_type = "resume"
        else:
            doc_type = "unknown"

        analyzed_data = {
            "document_type_hint": doc_type,
            "entities": entities,
            "raw_text": structured_data.get("raw_text")
        }

        return analyzed_data