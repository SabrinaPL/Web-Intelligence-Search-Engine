<script setup>
import { ref } from 'vue'

const searchQuery = ref('')
const searchResults = ref([])
const resultCount = ref(0)
const searchTime = ref(0)

const performSearch = async () => {
  if (!searchQuery.value.trim()) return
  
  const startTime = performance.now()
  
  try {
    const response = await fetch(`http://localhost:5000/api/v1/search?q=${encodeURIComponent(searchQuery.value)}`)
    const data = await response.json()
    
    searchResults.value = data.results || []
    resultCount.value = data.results?.length || 0
    
    const endTime = performance.now()
    searchTime.value = ((endTime - startTime) / 1000).toFixed(3)
  } catch (error) {
    console.error('Search error:', error)
    searchResults.value = []
    resultCount.value = 0
    searchTime.value = 0
  }
}

const handleKeyPress = (event) => {
  if (event.key === 'Enter') {
    performSearch()
  }
}
</script>

<template>
  <div class="search-engine">
    <h1 class="title">Search Engine</h1>
    
    <!-- Results info -->
    <div v-if="resultCount > 0" class="results-info">
      Found {{ resultCount }} results in {{ searchTime }} sec
    </div>
    
    <!-- Search bar -->
    <div class="search-bar">
      <input 
        v-model="searchQuery"
        @keypress="handleKeyPress"
        type="text" 
        placeholder="Enter search query..."
        class="search-input"
      />
      <button @click="performSearch" class="search-button">Search</button>
    </div>
    
    <!-- Results table -->
    <div v-if="searchResults.length > 0" class="results-table-container">
      <table class="results-table">
        <thead>
          <tr>
            <th>Link</th>
            <th>Score</th>
            <th>Content</th>
            <th>Location</th>
            <th>PageRank</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(result, index) in searchResults.slice(0, 5)" :key="index">
            <td>
              <a :href="result.link" target="_blank" rel="noopener">{{ result.displayName || result.link }}</a>
            </td>
            <td>{{ result.score }}</td>
            <td>{{ result.content }}</td>
            <td>{{ result.location }}</td>
            <td>{{ result.pageRank }}</td>
          </tr>
        </tbody>
      </table>
    </div>
    
    <!-- No results message -->
    <div v-else-if="resultCount === 0 && searchTime > 0" class="no-results">
      No results found
    </div>
  </div>
</template>

<style scoped>
.search-engine {
  max-width: 1200px;
  width: 100%;
  padding: 3rem;
}

.title {
  text-align: center;
  font-size: 3rem;
  font-weight: 700;
  margin-bottom: 2rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.results-info {
  text-align: center;
  font-size: 1rem;
  color: #5a67d8;
  margin-bottom: 1.5rem;
  font-weight: 500;
}

.search-bar {
  display: flex;
  gap: 1rem;
  margin-bottom: 2.5rem;
}

.search-input {
  flex: 1;
  padding: 1rem 1.5rem;
  font-size: 1.1rem;
  border: 2px solid #e2e8f0;
  border-radius: 12px;
  outline: none;
  transition: all 0.3s ease;
  background: white;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

.search-input:focus {
  border-color: #667eea;
  box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1);
}

.search-button {
  padding: 1rem 3rem;
  font-size: 1.1rem;
  font-weight: 600;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
}

.search-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5);
}

.search-button:active {
  transform: translateY(0);
}

.results-table-container {
  overflow-x: auto;
  border-radius: 16px;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.1);
  background: white;
}

.results-table {
  width: 100%;
  border-collapse: collapse;
}

.results-table thead {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.results-table th {
  padding: 1.25rem;
  text-align: left;
  font-weight: 600;
  color: white;
  font-size: 1rem;
  letter-spacing: 0.5px;
}

.results-table td {
  padding: 1rem 1.25rem;
  border-bottom: 1px solid #f0f4f8;
  color: #2d3748;
  font-size: 0.95rem;
}

.results-table tbody tr {
  transition: all 0.2s ease;
}

.results-table tbody tr:hover {
  background-color: #f7fafc;
  transform: scale(1.01);
}

.results-table tbody tr:last-child td {
  border-bottom: none;
}

.results-table a {
  color: #5a67d8;
  text-decoration: none;
  font-weight: 500;
  transition: color 0.2s ease;
}

.results-table a:hover {
  color: #764ba2;
  text-decoration: underline;
}

.no-results {
  text-align: center;
  padding: 4rem;
  color: #718096;
  font-size: 1.2rem;
  background: white;
  border-radius: 16px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
}
</style>