-- The style guide's own marks (showcase 2026-11-30). `[Proposed]{.proposed}`
-- is a pill on the page and bold "Proposed" in Word. In HTML the guide's
-- stylesheet and site/contents.js are written inline at the end of the
-- body, since tools/template.html has no slot for either and the preview is
-- one self-contained file.

local function read(path)
  local fh = assert(io.open(path, "r"))
  local s = fh:read("a")
  fh:close()
  return s
end

function Span(el)
  if el.classes:includes("proposed") and not FORMAT:match("html") then
    return pandoc.Strong(el.content)
  end
end

-- Word's contents list, as Pandoc's own --toc writes it (a field Word
-- updates on opening, since it is marked dirty), but placed after the title
-- and its subtitle and listing the guide's sections and subsections only.
local WORD_TOC = '<w:sdt><w:sdtPr><w:docPartObj><w:docPartGallery w:val="Table of Contents"/>'
  .. '<w:docPartUnique/></w:docPartObj></w:sdtPr><w:sdtContent>'
  .. '<w:p><w:pPr><w:pStyle w:val="TOCHeading"/></w:pPr><w:r><w:t>Contents</w:t></w:r></w:p>'
  .. '<w:p><w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/>'
  .. '<w:instrText xml:space="preserve">TOC \\o "2-3" \\h \\z \\u</w:instrText>'
  .. '<w:fldChar w:fldCharType="separate"/><w:fldChar w:fldCharType="end"/></w:r></w:p>'
  .. '</w:sdtContent></w:sdt>'

function Pandoc(doc)
  if FORMAT:match("docx") then
    -- Word draws the front matter's title in its Title style and records
    -- it as the document's title, so the `#` heading would repeat it: it is
    -- left out. The unlisted line under it becomes a subtitle, so the
    -- contents list (headings 2 and 3) does not pick it up, and the list
    -- follows it.
    local blocks = {}
    for _, b in ipairs(doc.blocks) do
      if b.t == "Header" and b.level == 1 then
        -- dropped: the Title paragraph says it
      elseif b.t == "Header" and b.classes:includes("unlisted") then
        table.insert(blocks, pandoc.Div({ pandoc.Para(b.content) },
          pandoc.Attr("", {}, { ["custom-style"] = "Subtitle" })))
        table.insert(blocks, pandoc.RawBlock("openxml", WORD_TOC))
      else
        table.insert(blocks, b)
      end
    end
    doc.blocks = blocks
    return doc
  end
  if not FORMAT:match("html") then return doc end
  local js = pandoc.utils.stringify(doc.meta["contents-js"] or "")
  -- A lab page drawn in one option (build.py's lab_option): the whole body
  -- in a div of the option's class, so options.css reaches it.
  local wrap = pandoc.utils.stringify(doc.meta["wrap-class"] or "")
  if wrap ~= "" then
    doc.blocks = { pandoc.Div(doc.blocks, pandoc.Attr("", { wrap })) }
  end
  -- guide-css, then options-css (box-options.md's mockup) when given.
  for _, key in ipairs({ "guide-css", "options-css" }) do
    local css = pandoc.utils.stringify(doc.meta[key] or "")
    if css ~= "" then
      table.insert(doc.blocks, pandoc.RawBlock("html", "<style>\n" .. read(css) .. "</style>"))
    end
  end
  if js ~= "" then
    table.insert(doc.blocks, pandoc.RawBlock("html", "<script>\n" .. read(js) .. "</script>"))
  end
  return doc
end
