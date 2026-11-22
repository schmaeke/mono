# {{title}} for qutebrowser
# Built with: {{command}}
#
# Source it from config.py: config.source("mono/{{name}}.py"). Flat, like the
# rest of Mono: the selected tab, completion item and menu entry are rows in
# bg4 with the text in ink, borders are rules, and matches and the progress
# take the hue (soft). Errors are ink, as there is no red. Web pages get
# prefers-color-scheme: {{variant}} (from qutebrowser's next start) and a {{variant}}
# background until they draw their own.

# Completion
c.colors.completion.fg = "{{text}}"
c.colors.completion.odd.bg = "{{bg1}}"
c.colors.completion.even.bg = "{{bg1}}"
c.colors.completion.category.fg = "{{ink}}"
c.colors.completion.category.bg = "{{bg2}}"
c.colors.completion.category.border.top = "{{bg2}}"
c.colors.completion.category.border.bottom = "{{bg2}}"
c.colors.completion.item.selected.fg = "{{ink}}"
c.colors.completion.item.selected.bg = "{{bg4}}"
c.colors.completion.item.selected.border.top = "{{bg4}}"
c.colors.completion.item.selected.border.bottom = "{{bg4}}"
c.colors.completion.item.selected.match.fg = "{{soft}}"
c.colors.completion.match.fg = "{{soft}}"
c.colors.completion.scrollbar.fg = "{{rule}}"
c.colors.completion.scrollbar.bg = "{{bg1}}"

# Context menu
c.colors.contextmenu.menu.fg = "{{text}}"
c.colors.contextmenu.menu.bg = "{{bg1}}"
c.colors.contextmenu.selected.fg = "{{ink}}"
c.colors.contextmenu.selected.bg = "{{bg4}}"
c.colors.contextmenu.disabled.fg = "{{faint}}"
c.colors.contextmenu.disabled.bg = "{{bg1}}"

# Downloads: from bg2 to bg4 as they progress
c.colors.downloads.bar.bg = "{{paper}}"
c.colors.downloads.start.fg = "{{text}}"
c.colors.downloads.start.bg = "{{bg2}}"
c.colors.downloads.stop.fg = "{{ink}}"
c.colors.downloads.stop.bg = "{{bg4}}"
c.colors.downloads.error.fg = "{{ink}}"
c.colors.downloads.error.bg = "{{bg3}}"

# Hints: ink on paper with a border in the hue, readable on any page
c.colors.hints.fg = "{{ink}}"
c.colors.hints.bg = "{{paper}}"
c.colors.hints.match.fg = "{{muted}}"
c.hints.border = "1px solid {{soft}}"

# Key hints
c.colors.keyhint.fg = "{{text}}"
c.colors.keyhint.bg = "{{bg1}}"
c.colors.keyhint.suffix.fg = "{{soft}}"

# Messages: info plain, warnings and errors in ink with a stronger border
c.colors.messages.info.fg = "{{text}}"
c.colors.messages.info.bg = "{{bg1}}"
c.colors.messages.info.border = "{{rule}}"
c.colors.messages.warning.fg = "{{ink}}"
c.colors.messages.warning.bg = "{{bg2}}"
c.colors.messages.warning.border = "{{soft}}"
c.colors.messages.error.fg = "{{ink}}"
c.colors.messages.error.bg = "{{bg3}}"
c.colors.messages.error.border = "{{ink}}"

# Prompts
c.colors.prompts.fg = "{{text}}"
c.colors.prompts.bg = "{{bg1}}"
c.colors.prompts.border = "1px solid {{rule}}"
c.colors.prompts.selected.fg = "{{ink}}"
c.colors.prompts.selected.bg = "{{bg4}}"

# Status bar: paper, as the dwl bar; modes other than normal lift it
c.colors.statusbar.normal.fg = "{{text}}"
c.colors.statusbar.normal.bg = "{{paper}}"
c.colors.statusbar.insert.fg = "{{ink}}"
c.colors.statusbar.insert.bg = "{{bg2}}"
c.colors.statusbar.passthrough.fg = "{{soft}}"
c.colors.statusbar.passthrough.bg = "{{bg2}}"
c.colors.statusbar.private.fg = "{{text}}"
c.colors.statusbar.private.bg = "{{bg3}}"
c.colors.statusbar.command.fg = "{{ink}}"
c.colors.statusbar.command.bg = "{{paper}}"
c.colors.statusbar.command.private.fg = "{{ink}}"
c.colors.statusbar.command.private.bg = "{{bg3}}"
c.colors.statusbar.caret.fg = "{{ink}}"
c.colors.statusbar.caret.bg = "{{bg4}}"
c.colors.statusbar.caret.selection.fg = "{{ink}}"
c.colors.statusbar.caret.selection.bg = "{{bg4}}"
c.colors.statusbar.progress.bg = "{{soft}}"
c.colors.statusbar.url.fg = "{{text}}"
c.colors.statusbar.url.hover.fg = "{{soft}}"
c.colors.statusbar.url.success.https.fg = "{{text}}"
c.colors.statusbar.url.success.http.fg = "{{muted}}"
c.colors.statusbar.url.warn.fg = "{{ink}}"
c.colors.statusbar.url.error.fg = "{{ink}}"

# Tabs: the selected one a row in bg4, the others muted on paper
c.colors.tabs.bar.bg = "{{paper}}"
c.colors.tabs.odd.fg = "{{muted}}"
c.colors.tabs.odd.bg = "{{paper}}"
c.colors.tabs.even.fg = "{{muted}}"
c.colors.tabs.even.bg = "{{paper}}"
c.colors.tabs.selected.odd.fg = "{{ink}}"
c.colors.tabs.selected.odd.bg = "{{bg4}}"
c.colors.tabs.selected.even.fg = "{{ink}}"
c.colors.tabs.selected.even.bg = "{{bg4}}"
c.colors.tabs.pinned.odd.fg = "{{soft}}"
c.colors.tabs.pinned.odd.bg = "{{paper}}"
c.colors.tabs.pinned.even.fg = "{{soft}}"
c.colors.tabs.pinned.even.bg = "{{paper}}"
c.colors.tabs.pinned.selected.odd.fg = "{{ink}}"
c.colors.tabs.pinned.selected.odd.bg = "{{bg4}}"
c.colors.tabs.pinned.selected.even.fg = "{{ink}}"
c.colors.tabs.pinned.selected.even.bg = "{{bg4}}"
c.colors.tabs.indicator.start = "{{rule}}"
c.colors.tabs.indicator.stop = "{{soft}}"
c.colors.tabs.indicator.error = "{{ink}}"

c.colors.tooltip.fg = "{{text}}"
c.colors.tooltip.bg = "{{bg2}}"

# Web pages
c.colors.webpage.bg = "{{paper}}"
c.colors.webpage.preferred_color_scheme = "{{variant}}"
