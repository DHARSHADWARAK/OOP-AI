from abc import ABC, abstractmethod

class InputHandler(ABC):
    """
    Abstract base class for all input handlers.
    Defines the contract for input processing.
    """

    @abstractmethod
    def load_input(self, source):
        """
        Load input from a given source.
        :param source: could be text, file path, etc.
        :return: raw input data
        """
        pass

    @abstractmethod
    def validate(self, data):
        """
        Validate the input data.
        :param data: raw input
        :return: True/False
        """
        pass

    @abstractmethod
    def preprocess(self, data):
        """
        Clean and normalize input.
        :param data: raw input
        :return: processed text
        """
        pass