from abc import ABC, abstractmethod

class Analyzer(ABC):
    """
    Abstract base class for analyzing structured data.
    """

    @abstractmethod
    def analyze(self, structured_data: dict):
        """
        Extract entities and insights from parsed data.
        :param structured_data: output from parser
        :return: analyzed data
        """
        pass