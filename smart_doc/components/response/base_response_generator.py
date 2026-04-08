from abc import ABC, abstractmethod

class ResponseGenerator(ABC):
    """
    Abstract base class for generating responses.
    """

    @abstractmethod
    def generate(self, decision: dict, analyzed_data: dict):
        """
        Generate a response based on decision and analyzed data.
        :param decision: output from DecisionEngine
        :param analyzed_data: output from Analyzer
        :return: response (string or dict)
        """
        pass