---
id: <% tp.frontmatter.type %>.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: <% tp.frontmatter.type %>
name: "<% tp.file.title %>"
status: <% tp.system.suggester(["draft", "ready"], ["draft", "ready"], false, "status") %>
known: false
