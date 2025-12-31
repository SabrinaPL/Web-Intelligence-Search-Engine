class AlgorithmService:
    def __init__(self):
        print('Algo service instantiated')
        
    # Algorithm based on the pseudocode from the lecture slides    
    def get_frequency_score(self, page, word_ids):
        score = 0
        
        # Iterate over each word in the search query (that is sent as word IDs)
        for query_word_id in word_ids:
            # Iterate over all words in the page
            for page_word_id in page.words:
                # Increase score by one if the page word matches the query word
                if page_word_id == query_word_id:
                    score += 1
        
        return score
            
    # def get_word_distance_score()
    # def get_location_score()
    # def normalize()
    # def calculate_pagerank()
