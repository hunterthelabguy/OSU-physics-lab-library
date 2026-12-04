-- A page's contents list, for the sticky left column (D-0210: every
-- handout and the lab handbook; D-0141 item 3).
--
-- HTML only. Reads the page's level 2 and 3 headings after its title and
-- course line, skipping any marked `.unlisted` (Pandoc's own convention),
-- and writes after the title and course line:
--
--   <div class="contents-layout">
--     <nav class="page-contents" aria-label="On this page"><details open>
--       <summary>On this page</summary><ol>...</ol></details></nav>
--     <div class="contents-body"> the page </div>
--   </div>
--
-- The list works with no script: every entry is a plain link to its
-- heading's id. site/contents.js only highlights the section in view and
-- folds the list on a phone. The wrapper keeps the page's own blocks in one
-- ordinary block box, so their margins collapse as they did; a grid on
-- `main` itself would stop that. Word, PDF and Markdown never run this.

if not FORMAT:match("html") then
  return {}
end

local function escape(s)
  return (s:gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"):gsub('"', "&quot;"))
end

local function listed(h)
  return (h.level == 2 or h.level == 3) and h.identifier ~= ""
    and not h.classes:includes("unlisted")
end

function Pandoc(doc)
  -- The title and the course line under it stay above the layout, full
  -- width, as the page's head. Quarto also needs the `#` heading to stay
  -- the first block: with a raw block before it, Quarto 1.10.18 moves it
  -- into its title block and tools/quarto_chrome.py finds no page to dress.
  local lead, rest = {}, {}
  local i = 1
  if doc.blocks[1] and doc.blocks[1].t == "Header" and doc.blocks[1].level == 1 then
    table.insert(lead, doc.blocks[1]); i = 2
    if doc.blocks[2] and doc.blocks[2].t == "Header" then
      table.insert(lead, doc.blocks[2]); i = 3
    end
  end
  for j = i, #doc.blocks do table.insert(rest, doc.blocks[j]) end

  -- The headings to list: the page's own, plus those placed directly in a
  -- `landscape` block (D-0140), which is a page layout, not a box: PH 212
  -- Lab 6's "Evaluation" and PH 213 Lab 6's "Rubric" sit in one. A box's
  -- own heading, or one deeper inside, is not listed.
  local heads = {}
  for _, b in ipairs(rest) do
    if b.t == "Header" then
      table.insert(heads, b)
    elseif b.t == "Div" and b.classes:includes("landscape") then
      for _, c in ipairs(b.content) do
        if c.t == "Header" then table.insert(heads, c) end
      end
    end
  end

  local out, open_sub, any = {}, false, false
  for _, b in ipairs(heads) do
    if listed(b) then
      local link = '<a href="#' .. escape(b.identifier) .. '">'
        .. escape(pandoc.utils.stringify(b.content)) .. "</a>"
      if b.level == 2 then
        if open_sub then table.insert(out, "</ol>") ; open_sub = false end
        if any then table.insert(out, "</li>") end
        table.insert(out, "<li>" .. link)
        any = true
      else
        if not any then
          -- an h3 before any h2 stands at the top level
          table.insert(out, "<li>" .. link .. "</li>")
        else
          if not open_sub then table.insert(out, "<ol>") ; open_sub = true end
          table.insert(out, "<li>" .. link .. "</li>")
        end
      end
    end
  end
  if open_sub then table.insert(out, "</ol>") end
  if any then table.insert(out, "</li>") end
  if #out == 0 then
    return doc
  end
  local nav = '<div class="contents-layout">\n'
    .. '<nav class="page-contents" aria-label="On this page"><details open>'
    .. '<summary>On this page</summary>\n<ol>\n' .. table.concat(out, "\n")
    .. '\n</ol>\n</details></nav>\n<div class="contents-body">'
  local blocks = {}
  for _, b in ipairs(lead) do table.insert(blocks, b) end
  table.insert(blocks, pandoc.RawBlock("html", nav))
  for _, b in ipairs(rest) do table.insert(blocks, b) end
  table.insert(blocks, pandoc.RawBlock("html", "</div>\n</div>"))
  doc.blocks = blocks
  return doc
end
