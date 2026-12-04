-- An equipment list (`::: equipment`, D-0212 (3)) runs on the page as one
-- wrapped line, its items separated by middle dots (themes/modern.css). A
-- list drawn without markers loses its list role in Safari, so VoiceOver
-- would stop announcing it as a list; `role="list"` keeps it. Pandoc's
-- lists carry no attributes, so the list is written as HTML here, with
-- nothing between one item and the next: whitespace there would show as a
-- gap and let a line start with a dot. Each item's own inlines are still Pandoc's, so
-- emphasis and links render as anywhere else. HTML only: the Word download
-- keeps its bulleted list, and the Markdown download is the source.

if not FORMAT:match("html") then return {} end

local function item_inlines(item)
  if #item ~= 1 or (item[1].t ~= "Plain" and item[1].t ~= "Para") then
    error("an equipment item is one line of text; found " .. #item .. " blocks, the first "
      .. (item[1] and item[1].t or "nothing"))
  end
  return item[1].content
end

local function run(list)
  local out = pandoc.Inlines({ pandoc.RawInline("html", '<ul role="list">') })
  for _, item in ipairs(list.content) do
    out:insert(pandoc.RawInline("html", "<li>"))
    out:extend(item_inlines(item))
    out:insert(pandoc.RawInline("html", "</li>"))
  end
  out:insert(pandoc.RawInline("html", "</ul>"))
  return pandoc.Plain(out)
end

return {
  {
    Div = function(el)
      if not el.classes:includes("equipment") then return nil end
      el.content = el.content:map(function(b)
        if b.t == "BulletList" then return run(b) end
        return b
      end)
      return el
    end,
  },
}
