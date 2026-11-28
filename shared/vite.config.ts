// Slidev's `--uno: ... dark-text-gray-600` rule in code.css expands into CSS that
// lightningcss (Vite 8's default CSS minifier) rejects, which breaks `slidev build`
// for every deck in this project. Skipping CSS minification avoids the failure.
export default {
  build: {
    cssMinify: false,
  },
}
