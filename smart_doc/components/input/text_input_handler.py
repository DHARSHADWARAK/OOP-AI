from .base_input_handler import InputHandler

class TextInputHandler(InputHandler):
    """
    Handles plain text input.
    """

    def load_input(self, source):
        # In this case, source is already text
        return source

    def validate(self, data):
        if not isinstance(data, str):
            raise ValueError("Input must be a string")
        if not data.strip():
            raise ValueError("Input text is empty")
        return True

    def preprocess(self, data):
        # Basic cleaning
        processed = data.strip()
        processed = processed.replace("\n", " ")
        return processed