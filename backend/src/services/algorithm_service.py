class AlgorithmService:
    def __init__(self):
        print('Algo service instantiated')
        
    # Algorithm based on the pseudocode from the lecture slides    
    def calculate_frequency_score(self, page, word_ids):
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
    
    # Algorithm based on the pseudocode from the lecture slides (lower scores = better)
    def calculate_location_score(self, page, word_ids):
        score = 0
        
        for query_word_id in word_ids:
            found = False
            
            # Iterate over all words in the page to find first occurrence
            for i in range(len(page.words)):
                page_word_id = page.words[i]
                
                # Score is the index of the first occurrence + 1 (to avoid zero scores)
                if page_word_id == query_word_id:
                    score += i + 1
                    # Stop once the word has been found
                    found = True
                    break
            
            # If the word is not found on the page, increase the score by a high value
            if not found:
                score += 100000
        
        # Return the score
        return score
            
        
    # def normalize()
    # def calculate_pagerank()
