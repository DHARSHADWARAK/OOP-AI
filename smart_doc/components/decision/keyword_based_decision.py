from .base_decision_engine import DecisionEngine

class KeywordBasedDecisionEngine(DecisionEngine):
    """
    Decision engine based on keyword frequency.
    """

    def decide(self, analyzed_data: dict):
        text = analyzed_data.get("raw_text", "").lower()

        # Keyword sets
        invoice_keywords = ["invoice", "amount", "total", "bill"]
        resume_keywords = ["skills", "experience", "education", "resume"]

        invoice_score = sum(word in text for word in invoice_keywords)
        resume_score = sum(word in text for word in resume_keywords)

        if invoice_score > resume_score:
            doc_type = "invoice"
            confidence = invoice_score / len(invoice_keywords)

        elif resume_score > invoice_score:
            doc_type = "resume"
            confidence = resume_score / len(resume_keywords)

        else:
            doc_type = "unknown"
            confidence = 0.0

        return {
            "document_type": doc_type,
            "confidence": round(confidence, 2)
        }