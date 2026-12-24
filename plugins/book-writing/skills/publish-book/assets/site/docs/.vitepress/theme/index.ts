import DefaultTheme from 'vitepress/theme'
import '@fontsource-variable/literata'
import BookLayout from './BookLayout.vue'
import Contents from './Contents.vue'
import './custom.css'

export default {
  extends: DefaultTheme,
  Layout: BookLayout,
  enhanceApp({ app }) {
    app.component('Contents', Contents)
  },
}
