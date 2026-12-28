import { createHash } from 'node:crypto'
import { existsSync, readdirSync, readFileSync } from 'node:fs'
import { join } from 'node:path'
import { defineConfig } from 'vitepress'
import { parse } from 'yaml'

const docs = join(import.meta.dirname, '..')
const book = parse(readFileSync(join(docs, '../book/book.yml'), 'utf8'))
const draft = book.status !== 'final'

type Chapter = { file: string; title: string; part?: string; epilogue?: boolean }

const split = (file: string) => {
  const text = readFileSync(file, 'utf8').replace(/\r\n/g, '\n')
  const found = /^---\n([\s\S]*?)\n---\n/.exec(text)
  return { meta: found ? parse(found[1]) : {}, body: (found ? text.slice(found[0].length) : text).trim() }
}

// `Chapter 2: Title`, numbered by file name, everywhere a chapter is named.
const heading = (file: string, title: string, epilogue?: boolean) => {
  if (epilogue) return `Epilogue: ${title}`
  const number = /^(\d+)-/.exec(file)?.[1]
  return number ? `Chapter ${Number(number)}: ${title}` : title
}

const chapters = (): Chapter[] =>
  readdirSync(join(docs, 'chapters')).filter(f => f.endsWith('.md')).sort()
    .map(f => ({ file: f.slice(0, -3), ...split(join(docs, 'chapters', f)).meta }))

// Chapters in file order. Consecutive chapters with the same `part` share a group.
function sidebar() {
  const groups: { text: string; items: { text: string; link: string }[] }[] = []
  for (const c of chapters()) {
    const part = c.part ?? 'Chapters'
    if (groups.at(-1)?.text !== part) groups.push({ text: part, items: [] })
    groups.at(-1)!.items.push({ text: heading(c.file, c.title ?? c.file, c.epilogue), link: `/chapters/${c.file}` })
  }
  return groups
}

// A recording made from an earlier version of the text is labelled, never hidden.
function recording(name: string, source = join(docs, 'chapters', `${name}.md`)) {
  const at = join(docs, 'public/audio', name)
  if (!existsSync(`${at}.mp3`) || !existsSync(`${at}.json`) || !existsSync(source)) return undefined
  const made = JSON.parse(readFileSync(`${at}.json`, 'utf8'))
  const { body } = split(source)
  return { src: `/audio/${name}`, current: made.text_sha256 === createHash('sha256').update(body).digest('hex') }
}

export default defineConfig({
  base: process.env.VITEPRESS_BASE || '/',
  lang: book.language ?? 'en',
  title: book.title,
  description: book.description ?? '',
  cleanUrls: true,
  head: draft ? [['meta', { name: 'robots', content: 'noindex, nofollow' }]] : [],
  markdown: {
    config(md) {
      // Prose may contain {{ braces }}; keep Vue from evaluating them.
      const text = md.renderer.rules.text!
      md.renderer.rules.text = (...args) => text(...args).replace(/\{\{/g, '&#123;&#123;')
    },
  },
  transformPageData(page) {
    const name = /^chapters\/(.+)\.md$/.exec(page.relativePath)?.[1]
    if (name) page.title = heading(name, page.frontmatter.title ?? name, page.frontmatter.epilogue)
    if (name) page.frontmatter.byline = book.author
    if (name) page.frontmatter.recording = recording(name)
    if (name) page.frontmatter.coverLabel = book.picture_label || 'An AI-made illustration.'
    if (page.relativePath === 'index.md') {
      page.frontmatter.recording = recording('back-cover', join(docs, '../book/back-cover.md'))
      page.frontmatter.listen = 'Listen to the back cover'
    }
  },
  themeConfig: {
    draft,
    author: book.author,
    chapters: chapters().map(c => ({ text: heading(c.file, c.title ?? c.file, c.epilogue), part: c.part, link: `/chapters/${c.file}` })),
    sidebar: sidebar(),
    outline: false,
    search: { provider: 'local' },
    docFooter: { prev: 'Previous chapter', next: 'Next chapter' },
  },
})
