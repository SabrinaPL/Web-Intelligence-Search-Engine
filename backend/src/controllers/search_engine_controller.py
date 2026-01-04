from flask import request, jsonify
import time

class SearchEngineController:
   def __init__(self, search_engine_service):
        self.search_engine_service = search_engine_service
    
   def get_search_result(self):
        print('in get search engine result in the controller')
        
        # Get query parameter from request
        query = request.args.get('q', '')
        
        if not query:
            return jsonify({
                'results': [],
                'query': query,
                'count': 0
            }), 400
        
        # Perform search
        start_time = time.time()
        results = self.search_engine_service.search(query)
        search_time = time.time() - start_time
        
        return jsonify({
            'results': results,
            'query': query,
            'count': len(results),
            'time': search_time
        }), 200