// Keep raw messages unchanged for memory and request inspection.
const assistantMarkdown = window.markdownit({ html: false, breaks: true })
  .disable("image")
  .use(window.texmath, {
    engine: window.katex,
    delimiters: ["dollars", "brackets"],
    katexOptions: {
      throwOnError: false,
      trust: false,
      maxExpand: 1000,
      maxSize: 10,
    },
  });

window.renderAssistantMarkdown = (source) => assistantMarkdown.render(source);
