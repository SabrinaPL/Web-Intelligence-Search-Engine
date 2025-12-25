from flask import request, jsonify

class SearchEngineController:
   def __init__(self, search_engine_service):
        self.search_engine_service = search_engine_service
    
   def get_search_result(self):
    print('in get search engine result in the controller')