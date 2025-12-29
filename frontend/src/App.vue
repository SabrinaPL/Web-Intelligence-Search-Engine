<script setup>
import SearchEngine from './components/SearchEngine.vue'
</script>

<template>
  <main>
    <SearchEngine />
  </main>
</template>

<style scoped>
main {
  width: 100%;
  min-height: 100vh;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0;
  margin: 0;
}
</style>
