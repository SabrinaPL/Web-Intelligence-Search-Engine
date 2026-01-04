from flask import Blueprint

def create_search_engine_blueprint(controller):
    # Create a blueprint for the search engine route
    search_engine_blueprint = Blueprint('search', __name__)

    @search_engine_blueprint.route('/search', methods=['GET'])
    def get_search_result():
        return controller.get_search_result()
    
    return search_engine_blueprint
