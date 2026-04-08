from abc import ABC, abstractmethod

class Parser(ABC):
    """
    Abstract base class for parsing input text into structured format.
    """

    @abstractmethod
    def parse(self, text: str):
        """
        Convert raw text into structured data.
        :param text: preprocessed input text
        :return: structured representation (dict)
        """
        pass