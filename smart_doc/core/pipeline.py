from utils.logger import setup_logger

logger = setup_logger()


class Pipeline:
    def __init__(self, input_handler, parser, analyzer, decision_engine, response_generator):
        self.input_handler = input_handler
        self.parser = parser
        self.analyzer = analyzer
        self.decision_engine = decision_engine
        self.response_generator = response_generator

        self.cache = {}

    def run(self, source):
        logger.info("Pipeline started")

        # Cache check
        if source in self.cache:
            logger.warning("Cache hit for input")
            return self.cache[source]

        try:
            # Step 1: Input
            logger.info("Loading input")
            raw_data = self.input_handler.load_input(source)

            logger.info("Validating input")
            self.input_handler.validate(raw_data)

            logger.info("Preprocessing input")
            processed_data = self.input_handler.preprocess(raw_data)

            # Step 2: Parse
            logger.info("Parsing data")
            structured_data = self.parser.parse(processed_data)

            # Step 3: Analyze
            logger.info("Analyzing data")
            analyzed_data = self.analyzer.analyze(structured_data)

            # Step 4: Decision
            logger.info("Making decision")
            decision = self.decision_engine.decide(analyzed_data)

            # Step 5: Response
            logger.info("Generating response")
            response = self.response_generator.generate(decision, analyzed_data)

            # Cache result
            self.cache[source] = response

            logger.info("Pipeline completed successfully")

            return response

        except Exception as e:
            logger.critical(f"Pipeline failed: {str(e)}")
            raise