<% tp.file.include("[[snippets/front-matter-header]]", {type: "quest"}) %>
client: ""
clientId: ""
pressure: ""
location: ""
locationId: ""
obstacle: ""
factions: []
factionIds: []
noncombatRoute: ""
consequence: ""
reward: ""
<% tp.file.include("[[snippets/front-matter-footer]]", {voyage: "false", tag: "vantarum/quest"}) %>

# <% tp.file.title %>
<% tp.file.cursor() %><% tp.file.include("[[snippets/quest-recipe]]") %>

<% tp.file.include("[[snippets/hidden-info]]") %>
