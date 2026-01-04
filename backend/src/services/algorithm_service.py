# Algorithms based on the pseudocode from the lecture slides  
class AlgorithmService:
    def __init__(self):
        print('Algo service instantiated')
          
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
    
    # Lower scores = better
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
        
        return score
     
    # Normalizes scores to a range between 0 and 1        
    def normalize_scores(self, scores, small_is_better):
        normalized_scores = []
        
        # Smaller values will be inverted to higher scores and scaled between 0 and 1
        if small_is_better:
            # Find min value in the array
            min_score = min(scores)
            
            # Divide the min value by the score (and avoid division by zero)
            for score in scores:
                normalized_scores.append(float(min_score) / max(score, 0.00001))
        else:
            # Higher values shall be scaled between 0 and 1
            # Find max value in the array
            max_score = max(scores)
            
            # To avoid division by zero
            max_score = max(max_score, 0.00001)
            
            # When we have a max value, divide all scores by it
            for score in scores:
                normalized_scores.append(float(score) / max_score)
        
        return normalized_scores
    
    # Calculate page rank value for a page
    def iterate_pr(self, page, pages):
        page_rank = 0
        
        # Extract the path from the URL (e.g., '/wiki/Page_name' from full URL)
        # This is needed because links are stored as paths, not full URLs
        page_path = '/' + '/'.join(page.url.split('/')[3:]) if '/' in page.url else page.url
        
        # Iterate over all pages
        for other_page in pages:
            # Check if the other page links to this page
            if page_path in other_page.links:
                # If it does, increase score
                num_links = len(other_page.links)
                if num_links > 0:
                    page_rank += other_page.page_rank / num_links
        
        # Calculate and return PR
        page_rank = 0.85 * page_rank + 0.15

        return page_rank
    
    def calculate_pagerank(self, pages, max_iterations=20):        
        # Iterate over all pages for a number of iterations
        for _ in range(max_iterations):
            # Calculate pagerank values for all pages
            ranks = [self.iterate_pr(page, pages) for page in pages]
        
            # Set new pagerank values for all pages
            for j in range(len(pages)):
                pages[j].page_rank = ranks[j]
