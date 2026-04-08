from .base_response_generator import ResponseGenerator

class TemplateResponseGenerator(ResponseGenerator):
    """
    Generates responses using predefined templates.
    """

    def generate(self, decision: dict, analyzed_data: dict):
        doc_type = decision.get("document_type", "unknown")
        confidence = decision.get("confidence", 0)
        entities = analyzed_data.get("entities", {})

        if doc_type == "invoice":
            return self._invoice_response(entities, confidence)

        elif doc_type == "resume":
            return self._resume_response(confidence)

        else:
            return self._unknown_response()

    def _invoice_response(self, entities, confidence):
        amount = entities.get("amount", "unknown amount")
        date = entities.get("date", "unknown date")
        doc_id = entities.get("id", "unknown id")

        return (
            f"This document is identified as an invoice "
            f"(Confidence: {confidence}). "
            f"Invoice ID: {doc_id}, Amount: {amount}, Date: {date}."
        )

    def _resume_response(self, confidence):
        return (
            f"This document appears to be a resume "
            f"(Confidence: {confidence}). "
            f"It contains professional information such as skills and experience."
        )

    def _unknown_response(self):
        return "The document type could not be determined."