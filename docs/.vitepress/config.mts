import { createHash } from 'node:crypto'
import { existsSync, readFileSync } from 'node:fs'
import { join } from 'node:path'
import { defineConfig } from 'vitepress'

const docs = join(import.meta.dirname, '..')

// The player for a chapter page. A recording of older text is labelled, never hidden.
function recording(page: string) {
  const front = page === 'the-relay/index.md'
  const name = front ? 'back-cover' : /^the-relay\/(\d+-.+)\.md$/.exec(page)?.[1]
  const source = front ? join(docs, '../examples/the-relay/book/back-cover.md') : join(docs, page)
  const at = join(docs, 'public/audio', name ?? '')
  if (!name || !existsSync(`${at}.mp3`) || !existsSync(`${at}.json`)) return undefined
  const body = readFileSync(source, 'utf8').replace(/\r\n/g, '\n').replace(/^---\n[\s\S]*?\n---\n/, '').trim()
  const made = JSON.parse(readFileSync(`${at}.json`, 'utf8'))
  return { src: `/audio/${name}`, current: made.text_sha256 === createHash('sha256').update(body).digest('hex') }
}

export default defineConfig({
  base: '/BookWritingSkills/',
  lang: 'en-US',
  title: 'BookWritingSkills',
  description: 'Claude Code skills for writing a book with you, one chapter at a time.',
  cleanUrls: true,
  transformPageData(page) {
    if (/^the-relay\/\d+-/.test(page.relativePath)) page.frontmatter.byline = 'John T. Leonard'
    const chapter = /^the-relay\/(\d+)-/.exec(page.relativePath)?.[1]
    if (chapter) page.title = page.frontmatter.epilogue ? `Epilogue: ${page.frontmatter.title}` : `Chapter ${Number(chapter)}: ${page.frontmatter.title}`
    page.frontmatter.recording = recording(page.relativePath)
    if (page.relativePath === 'the-relay/index.md') page.frontmatter.listen = 'Listen to the back cover'
  },
  themeConfig: {
    nav: [
      { text: 'How it works', link: '/guide/how-it-works' },
      { text: 'Install', link: '/guide/install' },
      { text: 'Skills', link: '/guide/skills' },
      { text: 'Sample book', link: '/the-relay/' },
    ],
    sidebar: [
      { text: 'Guide', items: [
        { text: 'Install', link: '/guide/install' },
        { text: 'How it works', link: '/guide/how-it-works' },
        { text: 'Skills', link: '/guide/skills' },
      ] },
      { text: 'Sample book: The Relay', items: [
        { text: 'About this sample', link: '/the-relay/' },
        { text: 'Chapter 1: The Echo', link: '/the-relay/01-the-echo' },
        { text: 'Chapter 2: The World That Shouldn\'t Be There', link: '/the-relay/02-the-world-that-shouldnt-be-there' },
          { text: 'Chapter 3: The Reply', link: '/the-relay/03-the-reply' },
          { text: 'Epilogue: The Silent One', link: '/the-relay/04-the-silent-one' },
      ] },
    ],
    outline: false,
    draft: false,
    search: { provider: 'local' },
    socialLinks: [{ icon: 'github', link: 'https://github.com/jlnerd/BookWritingSkills' }],
  },
})
