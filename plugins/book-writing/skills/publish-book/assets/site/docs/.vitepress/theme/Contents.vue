<script setup lang="ts">
import { useData, withBase } from 'vitepress'

const { theme } = useData()
</script>

<template>
  <ol class="contents">
    <template v-for="(c, i) in theme.chapters" :key="c.link">
      <li v-if="c.part && c.part !== theme.chapters[i - 1]?.part" class="part">{{ c.part }}</li>
      <li><a :href="withBase(c.link)">{{ c.text }}</a></li>
    </template>
    <li v-if="!theme.chapters.length">The first chapter is on its way.</li>
  </ol>
</template>
