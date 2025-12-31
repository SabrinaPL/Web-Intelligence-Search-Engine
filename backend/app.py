from flask import Flask
from src.config.cors import configure_cors
from src.routes.router import main_blueprint
from src.routes.api.v1.health import health_blueprint
from src.routes.api.v1.search_engine_router import create_search_engine_blueprint
from src.services.search_engine_service import SearchEngineService
from src.services.algorithm_service import AlgorithmService
from src.controllers.search_engine_controller import SearchEngineController
from src.util.file_reader import FileReader

app = Flask(__name__)
configure_cors(app)
 
try:
    # TODO: load and index search engine data at startup
    file_reader = FileReader()
    file_reader.read_files('src/data/Links/Games', 'src/data/Links/Programming', 'src/data/Words/Games', 'src/data/Words/Programming')
    
    # Print for testing
    print("Pages:", len(file_reader.pages))
    print("Words:", len(file_reader.word_to_id))
    print("First page:", file_reader.pages[0].url)
    
    # Instantiate and DI-inject necessary dependencies and search engine data into services
    algorithm_service = AlgorithmService()
    # TODO: calculate PageRank for pages

    # Instantiate search engine service with pages and word mapping
    search_engine_service = SearchEngineService(file_reader.pages, file_reader.word_to_id)
    
    # Instantiate controllers
    search_engine_controller = SearchEngineController(search_engine_service)

    # Register the main router and health check blueprint
    app.register_blueprint(main_blueprint)     
    app.register_blueprint(health_blueprint, url_prefix="/api/v1")
    
    # Create and register remaining blueprints 
    search_engine_blueprint = create_search_engine_blueprint(search_engine_controller)
    app.register_blueprint(search_engine_blueprint, url_prefix="/api/v1")
         
except Exception as e:
    print(f"Error loading text files: {e}")
    
if __name__ == "__main__": 
    app.run(host="0.0.0.0", port=5000, debug=True)
