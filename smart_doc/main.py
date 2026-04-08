from config.config import ConfigLoader
from factories.component_factory import ComponentFactory
from core.pipeline import Pipeline


def main():
    config = ConfigLoader()

    input_handler = ComponentFactory.get_input_handler(config.get("input_handler"))
    parser = ComponentFactory.get_parser(config.get("parser"))
    analyzer = ComponentFactory.get_analyzer()
    decision_engine = ComponentFactory.get_decision_engine(config.get("decision_engine"))
    response_generator = ComponentFactory.get_response_generator()

    pipeline = Pipeline(
        input_handler,
        parser,
        analyzer,
        decision_engine,
        response_generator
    )
    

    # input_text = "Invoice INV-123 dated 10 Jan amount ₹5000"

    # # print(pipeline.run(input_text))
    # print(pipeline.run(input_text))


if __name__ == "__main__":
    main()