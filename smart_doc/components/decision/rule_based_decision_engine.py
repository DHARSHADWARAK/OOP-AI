from .base_decision_engine import DecisionEngine

class RuleBasedDecisionEngine(DecisionEngine):
    """
    Rule-based decision engine for document classification.
    """

    def decide(self, analyzed_data: dict):
        text = analyzed_data.get("raw_text", "").lower()
        entities = analyzed_data.get("entities", {})
        hint = analyzed_data.get("document_type_hint", "unknown")

        # Rule-based classification
        if "invoice" in text and "amount" in entities:
            final_type = "invoice"

        elif ("resume" in text or "skills" in text) and len(entities) >= 0:
            final_type = "resume"

        elif hint != "unknown":
            final_type = hint

        else:
            final_type = "unknown"

        decision = {
            "document_type": final_type,
            "confidence": self._calculate_confidence(final_type, entities)
        }

        return decision

    def _calculate_confidence(self, doc_type, entities):
        # Simple heuristic scoring
        score = 0

        if doc_type == "invoice":
            if "amount" in entities:
                score += 0.5
            if "date" in entities:
                score += 0.3
            if "id" in entities:
                score += 0.2

        elif doc_type == "resume":
            score += 0.6  # basic assumption

        return min(score, 1.0)