from .base_parser import Parser

class SimpleTextParser(Parser):
    """
    Basic parser that splits text into tokens.
    """

    def parse(self, text: str):
        tokens = text.split()

        structured_data = {
            "raw_text": text,
            "tokens": tokens
        }

        return structured_data