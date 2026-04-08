import re
from .base_parser import Parser

class RegexParser(Parser):
    """
    Advanced parser using regex to extract structured patterns.
    """

    def parse(self, text: str):
        tokens = text.split()

        # Regex patterns
        dates = re.findall(r"\b\d{1,2}\s(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b", text)
        amounts = re.findall(r"[₹$]?\s?-?\d+", text)
        ids = re.findall(r"\b[A-Z]{2,}-\d+\b", text)

        structured_data = {
            "raw_text": text,
            "tokens": tokens,
            "dates": dates,
            "amounts": amounts,
            "ids": ids
        }

        return structured_data