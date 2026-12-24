import { defineConfig } from 'vitepress'

export default defineConfig({
  base: '/BookWritingSkills/',
  lang: 'en-US',
  title: 'BookWritingSkills',
  description: 'Claude Code skills for writing a book with you, one chapter at a time.',
  cleanUrls: true,
  themeConfig: {
    nav: [
      { text: 'How it works', link: '/guide/how-it-works' },
      { text: 'Skills', link: '/guide/skills' },
      { text: 'Sample book', link: '/the-relay/' },
    ],
    sidebar: [
      { text: 'Guide', items: [
        { text: 'How it works', link: '/guide/how-it-works' },
        { text: 'Skills', link: '/guide/skills' },
      ] },
      { text: 'Sample book: The Relay', items: [
        { text: 'About this sample', link: '/the-relay/' },
        { text: '1. The Echo', link: '/the-relay/01-the-echo' },
      ] },
    ],
    outline: false,
    search: { provider: 'local' },
    socialLinks: [{ icon: 'github', link: 'https://github.com/jlnerd/BookWritingSkills' }],
  },
})
