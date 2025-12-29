class SearchEngineService:
    def __init__(self, pages=None, word_to_id=None):
        self.pages = pages or []
        self.word_to_id = word_to_id or {}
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
 
