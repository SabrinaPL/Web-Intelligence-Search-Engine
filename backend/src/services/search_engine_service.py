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
        
        # Calculate score for each page in the pages database
        frequency_scores = []
        location_scores = []
        pagerank_scores = []
        
        for page in self.pages:
            # Calculate frequency score (content score)
            freq_score = self.algorithm_service.calculate_frequency_score(page, word_ids)
            frequency_scores.append(freq_score)
            
            # Calculate location score
            loc_score = self.algorithm_service.calculate_location_score(page, word_ids)
            location_scores.append(loc_score)
            
            # Collect PageRank scores
            pagerank_scores.append(page.page_rank)
        
        # Normalize scores (normalize over ALL pages, not just search results)
        normalized_frequency = self.algorithm_service.normalize_scores(frequency_scores, small_is_better=False)
        normalized_location = self.algorithm_service.normalize_scores(location_scores, small_is_better=True)
        normalized_pagerank = self.algorithm_service.normalize_scores(pagerank_scores, small_is_better=False)
        
        # Generate result list
        results = []

        for i in range(len(self.pages)):
            page = self.pages[i]
            
            # Print for debugging
            print(f"Page: {page.url}, Freq Score: {frequency_scores[i]}, Loc Score: {location_scores[i]}, PageRank: {page.page_rank}")
             
            # Only include results where the word appears at least once
            if frequency_scores[i] > 0:
                # Calculate sum of weighted scores (using normalized PageRank)
                weighted_score = 1.0 * normalized_frequency[i] + 0.8 * normalized_location[i] + 0.5 * normalized_pagerank[i]
                
                # Extract page name from URL for display
                page_name = page.url.split('/')[-1] if '/' in page.url else page.url
                
                results.append({
                    'link': page.url,
                    'displayName': page_name,
                    'score': round(weighted_score, 2),
                    'content': round(normalized_frequency[i] * 1.0, 2),
                    'location': round(normalized_location[i] * 0.8, 2),
                    'pageRank': round(normalized_pagerank[i] * 0.5, 2)
                })
        
        # Sort result list with highest score first
        results.sort(key=lambda x: x['score'], reverse=True)
        
        # Return results
        return results
        