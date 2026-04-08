import os
from .base_input_handler import InputHandler

class FileInputHandler(InputHandler):
    """
    Handles file-based input (TXT for now).
    """

    def load_input(self, source):
        # source = file path
        if not os.path.exists(source):
            raise FileNotFoundError(f"File not found: {source}")

        with open(source, 'r', encoding='utf-8') as file:
            data = file.read()

        return data

    def validate(self, data):
        if not data:
            raise ValueError("File is empty")
        return True

    def preprocess(self, data):
        processed = data.strip()
        processed = processed.replace("\n", " ")
        return processed