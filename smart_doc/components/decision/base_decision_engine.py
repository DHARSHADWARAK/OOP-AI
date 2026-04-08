from abc import ABC, abstractmethod

class DecisionEngine(ABC):
    """
    Abstract base class for decision making.
    """

    @abstractmethod
    def decide(self, analyzed_data: dict):
        """
        Make final decision based on analyzed data.
        :param analyzed_data: output from analyzer
        :return: decision result
        """
        pass