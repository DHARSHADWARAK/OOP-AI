from components.input.text_input_handler import TextInputHandler
from components.input.file_input_handler import FileInputHandler

from components.parser.simple_text_parser import SimpleTextParser
from components.parser.regex_parser import RegexParser

from components.analyzer.rule_based_analyzer import RuleBasedAnalyzer

from components.decision.rule_based_decision_engine import RuleBasedDecisionEngine
from components.decision.keyword_based_decision import KeywordBasedDecisionEngine

from components.response.template_response_generator import TemplateResponseGenerator


class ComponentFactory:
    """
    Factory for creating system components.
    """

    # Mapping dictionaries (cleaner than if-else chains)
    INPUT_HANDLERS = {
        "text": TextInputHandler,
        "file": FileInputHandler
    }

    PARSERS = {
        "simple": SimpleTextParser,
        "regex": RegexParser
    }

    DECISION_ENGINES = {
        "rule": RuleBasedDecisionEngine,
        "keyword": KeywordBasedDecisionEngine
    }

    @staticmethod
    def get_input_handler(handler_type):
        if handler_type not in ComponentFactory.INPUT_HANDLERS:
            raise ValueError(f"Invalid input handler: {handler_type}")

        return ComponentFactory.INPUT_HANDLERS[handler_type]()

    @staticmethod
    def get_parser(parser_type):
        if parser_type not in ComponentFactory.PARSERS:
            raise ValueError(f"Invalid parser: {parser_type}")

        return ComponentFactory.PARSERS[parser_type]()

    @staticmethod
    def get_analyzer():
        return RuleBasedAnalyzer()

    @staticmethod
    def get_decision_engine(engine_type):
        if engine_type not in ComponentFactory.DECISION_ENGINES:
            raise ValueError(f"Invalid decision engine: {engine_type}")

        return ComponentFactory.DECISION_ENGINES[engine_type]()

    @staticmethod
    def get_response_generator():
        return TemplateResponseGenerator()