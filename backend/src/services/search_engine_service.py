from src.services.algorithm_service import AlgorithmService

class SearchEngineService:
    def __init__(self, pages=None, word_to_id=None):
        self.pages = pages or []
        self.word_to_id = word_to_id or {}
        self.algorithm_service = AlgorithmService()
        print('Search engine service instantiated')
    
    def get_id_for_word(self, word):
        return self.word_to_id.get(word.lower())
    
    def search(self, query):
        if not query or not query.strip():
            return []
        
        # Split query into words and convert to word IDs
        query_words = query.lower().split()
        word_ids = []
        
        for word in query_words:
            word_id = self.get_id_for_word(word)
            if word_id is not None:
                word_ids.append(word_id)
        
        if not word_ids:
            return []
    
        # Calculate scores for each page
        num_pages = len(self.pages)
        frequency_scores = []
        location_scores = []
        pagerank_scores = []
        
        results = []
        
        for page in self.pages:
            # TODO: Calculate frequency score
            frequency_score = self.algorithm_service.calculate_frequency_score(page, word_ids)
            frequency_scores.append(frequency_score)
              
            # TODO:Calculate location score
            location_score = self.algorithm_service.calculate_location_score(page, word_ids)
            location_scores.append(location_score)
            
            # TODO: Get PageRank score
            # TODO: Normalize scores
            # TODO:Generate result list
            # TODO: Only include results where the word appears at least once?
            # TODO: Calculate weighted sum of scores

            # Extract page name from URL for display
            page_name = page.url.split('/')[-1] if '/' in page.url else page.url
                
            results.append({
                'link': page.url,
                'displayName': page_name,
                'score': 0,  # TODO: add logic to calculate score 
                'content': 0,  # TODO: add content score?
                'location': 0,  # TODO: add logic to find word locations
                'pageRank': page.page_rank  # TODO: add page rank logic
            })
        
        # Test print frequency scores
        # print(frequency_scores)
        print(location_scores)
        
        return results
 