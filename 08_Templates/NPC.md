<% tp.file.include("[[snippets/front-matter-header]]", {type: "npc"}) %>
role: ""
faction: ""
factionId: ""
location: ""
locationId: ""
<% tp.file.include("[[snippets/front-matter-footer]]", {voyage: "true", tag: "vantarum/npc"}) %>

# <% tp.file.title %>

## Description
> [!info] Brief description
<% tp.file.cursor() %>
## Personality
- 

## Goals
- 

## At The Table
- Role: <% tp.frontmatter.role %>
- Faction: <% tp.frontmatter.faction %>
- Location: <% tp.frontmatter.location %>

<% tp.file.include("[[snippets/hidden-info]]", {heading: "Secrets"}) %>
