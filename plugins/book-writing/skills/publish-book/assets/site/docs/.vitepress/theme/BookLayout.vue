<script setup lang="ts">
import { useData, withBase } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
import { computed, ref, watch } from 'vue'

const { frontmatter, theme } = useData()
const recording = computed(() => frontmatter.value.recording)
const audio = ref<HTMLAudioElement>()
const speed = ref(1)
watch([speed, audio], () => { if (audio.value) audio.value.playbackRate = speed.value })
</script>

<template>
  <DefaultTheme.Layout>
    <template #doc-before>
      <figure v-if="frontmatter.cover" class="cover">
        <img :src="withBase(frontmatter.cover.src)" width="1344" height="640" :alt="frontmatter.cover.alt">
        <figcaption>{{ frontmatter.coverLabel }}</figcaption>
      </figure>
      <p v-if="frontmatter.byline" class="byline">by {{ frontmatter.byline }}</p>
      <p v-if="theme.draft" class="draft">Draft. This book is still being written, and chapters may change.</p>
      <figure v-if="recording" class="player">
        <figcaption>{{ recording.current ? (frontmatter.listen || 'Listen to this chapter') : 'Listen (recorded from an earlier version)' }}</figcaption>
        <audio ref="audio" :key="recording.src" controls preload="metadata" :src="withBase(`${recording.src}.mp3`)" />
        <div class="row">
          <label>Speed
            <select id="speed" v-model.number="speed">
              <option v-for="s in [0.8, 1, 1.2, 1.5, 2]" :key="s" :value="s">{{ s }}×</option>
            </select>
          </label>
          <span>Synthetic voices. <a :href="withBase(`${recording.src}.txt`)" target="_blank">Transcript</a></span>
        </div>
      </figure>
    </template>
  </DefaultTheme.Layout>
</template>
