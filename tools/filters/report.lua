-- The Word handout as the group's lab report (D-0225; spec
-- docs/superpowers/specs/2026-12-15-word-report-pilot-design.md): the
-- website's cards, lines for names, date and Lab Instructor under the title,
-- and an answer space after each lettered part, or at the end of a question
-- without parts; tools/answer-prompts.json gives its words, and a question
-- it lists its own spaces. Runs last, and only for a Word file whose metadata
-- says `report` (tools/downloads.py). questions.lua hands it each question
-- and checkpoint with its `label` and `level`; labels.lua has already put
-- the words of a tip and a step list first in their blocks.
--
-- A card is a one-column table written as raw OpenXML around Pandoc's own
-- blocks, as questions.lua's box is (D-0082), because a Word style never
-- reaches list items. Its band is a row of its own, so Word repeats it on
-- the next page when the card breaks. Lengths are in twips.

local WIDTH = 10080   -- Letter less 0.75 in margins, tools/reference.docx's page
local ANSWER_EDGE = "8E9089"   -- Crater, 3.23:1 on white (WCAG 1.4.11)
local PAD = 200       -- a card's side padding
local LIST = 720      -- one list level's indent in Pandoc's Word lists
local GAP = '<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="280" w:lineRule="exact"/></w:pPr></w:p>'
-- A table cell must end in a paragraph; this one is 1 pt tall.
local END = '<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="20" w:lineRule="exact"/></w:pPr></w:p>'

local colours, controls, prompts, listed = {}, 0, nil, nil

local function raw(xml) return pandoc.RawBlock("openxml", xml) end

local function escape(s) return (s:gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"):gsub('"', "&quot;")) end

-- A prompt Word clears at the first keystroke: the control then removes
-- itself (`temporary`), so no frame or second box is left to copy.
-- downloads.report_parts() stores its words under `part`, as Word does.
local function control(title, part, words, paragraph)
  controls = controls + 1
  local run = '<w:r><w:rPr><w:rStyle w:val="PlaceholderText"/></w:rPr><w:t>' .. words .. '</w:t></w:r>'
  return '<w:sdt><w:sdtPr><w:alias w:val="' .. title .. '"/><w:id w:val="' .. controls .. '"/>'
    .. '<w:placeholder><w:docPart w:val="' .. part .. '"/></w:placeholder><w:temporary/><w:showingPlcHdr/>'
    .. '<w15:appearance w15:val="hidden"/>' .. (paragraph and "" or "<w:text/>") .. '</w:sdtPr><w:sdtContent>'
    .. (paragraph and '<w:p>' .. paragraph .. run .. '</w:p>' or run) .. '</w:sdtContent></w:sdt>'
end

local function edges(colour, size, names)
  local out = {}
  for _, side in ipairs({ "top", "left", "bottom", "right" }) do
    table.insert(out, "<w:" .. side .. (names[side] and ' w:val="single" w:sz="' .. size .. '" w:space="'
      .. (names.space or 0) .. '" w:color="' .. colour .. '"/>' or ' w:val="nil"/>'))
  end
  return table.concat(out)
end
local ALL = { top = true, left = true, bottom = true, right = true }

-- An answer space is a one-cell table, not a bordered paragraph: Word's
-- backspace on an empty indented line moves its indent first, which split
-- a bordered paragraph's box in two (the owner's check, 2026-12-17).
-- Word 16 drew these boxes in line with the card's text on both sides
-- (rendered 2026-12-17, the file in Compatibility Mode). A change of
-- compatibility mode can move table indents: render it again then.
local SPACER = raw('<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="200" w:lineRule="exact"/></w:pPr></w:p>')
local function answer(title, kind, indent, room)
  local width = room - indent
  return raw('<w:tbl><w:tblPr><w:tblW w:w="' .. width .. '" w:type="dxa"/><w:tblInd w:w="' .. indent
    .. '" w:type="dxa"/><w:tblBorders>' .. edges(ANSWER_EDGE, 4, ALL) .. '<w:insideH w:val="nil"/></w:tblBorders>'
    .. '<w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="80" w:type="dxa"/><w:left w:w="140" w:type="dxa"/>'
    .. '<w:bottom w:w="80" w:type="dxa"/><w:right w:w="140" w:type="dxa"/></w:tblCellMar><w:tblLook w:val="0000"/>'
    .. '</w:tblPr><w:tblGrid><w:gridCol w:w="' .. width .. '"/></w:tblGrid><w:tr><w:tc><w:tcPr><w:tcW w:w="' .. width
    .. '" w:type="dxa"/></w:tcPr>' .. control(title, "Lab" .. kind, escape(prompts[kind]),
      '<w:pPr><w:pStyle w:val="BodyText"/><w:spacing w:before="0" w:after="0"/></w:pPr>')
    .. '</w:tc></w:tr></w:tbl>')
end

-- A card `width` wide: a band of `colour` with the title in `ink`, or, for a
-- tip or a step list, the left edge alone with the title as a filled tab.
local function card(blocks, width, indent, colour, title, style, ink)
  local tab = not style
  local cell = '<w:tc><w:tcPr><w:tcW w:w="' .. width .. '" w:type="dxa"/>'
  local xml = '<w:tbl><w:tblPr><w:tblW w:w="' .. width .. '" w:type="dxa"/><w:tblInd w:w="' .. indent
    .. '" w:type="dxa"/><w:tblBorders>' .. edges(colour, tab and 24 or 12, tab and { left = true } or ALL)
    -- Or the default table style draws its own thin dark line under the band.
    .. '<w:insideH w:val="nil"/>'
    .. '</w:tblBorders><w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="60" w:type="dxa"/><w:left w:w="'
    .. PAD .. '" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/><w:right w:w="' .. PAD
    .. '" w:type="dxa"/></w:tblCellMar><w:tblLook w:val="0000"/></w:tblPr><w:tblGrid><w:gridCol w:w="'
    .. width .. '"/></w:tblGrid>'
  if title and not tab then
    -- A box title looks the same at every heading level: 13 pt, upright.
    local look, size = "", ""
    if style:match("^Heading") then look, size = '<w:i w:val="0"/>', '<w:sz w:val="26"/>' end
    xml = xml .. '<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>' .. cell
      .. '<w:shd w:val="clear" w:color="auto" w:fill="' .. colour .. '"/></w:tcPr><w:p><w:pPr><w:pStyle w:val="'
      .. style .. '"/><w:keepNext/><w:spacing w:before="20" w:after="20"/></w:pPr><w:r><w:rPr><w:b/>'
      .. look .. '<w:color w:val="' .. ink .. '"/>' .. size .. '</w:rPr><w:t>' .. escape(title) .. '</w:t></w:r></w:p></w:tc></w:tr>'
  end
  local out = { raw(xml .. '<w:tr>' .. cell .. '</w:tcPr>') }
  if tab then
    -- No-break spaces: Word leaves a plain one at a line's end unfilled.
    table.insert(out, raw('<w:p><w:pPr><w:keepNext/><w:spacing w:before="0" w:after="60"/></w:pPr><w:r><w:rPr><w:b/>'
      .. '<w:color w:val="FFFFFF"/><w:shd w:val="clear" w:color="auto" w:fill="' .. colour .. '"/></w:rPr><w:t>\u{a0}'
      .. escape(title) .. '\u{a0}</w:t></w:r></w:p>'))
  end
  for _, b in ipairs(blocks) do table.insert(out, b) end
  table.insert(out, raw(END .. '</w:tc></w:tr></w:tbl>'))
  table.insert(out, raw(GAP))
  return out
end

local draw

-- `room`: the card's inner width.
local function answers(el, room)
  local title = "Answer to " .. el.attributes.label
  -- A spacer parts a box from what follows it, and two boxes, which Word
  -- would otherwise join (D-0179); none after the card's last box, or it can
  -- spill onto the next page under a repeated band.
  local out, parts = pandoc.Blocks({}), false
  for n, b in ipairs(el.content) do
    if b.t == "OrderedList" and b.style == "LowerAlpha" then
      parts = true
      for i, item in ipairs(b.content) do
        -- Word joins two tables that touch (D-0179).
        if item[#item] and item[#item].t == "Table" then item:insert(SPACER) end
        item:insert(answer(title .. ", part " .. string.char(96 + b.start - 1 + i), "text", LIST, room))
        if i < #b.content or n < #el.content then item:insert(SPACER) end
      end
    end
    out:insert(b)
  end
  local kinds = listed[el.identifier]
  if kinds and parts then error(el.identifier .. " has lettered parts; tools/answer-prompts.json cannot list it") end
  for i, kind in ipairs(parts and {} or kinds or { "text" }) do
    if not prompts[kind] then error("tools/answer-prompts.json has no words for " .. kind) end
    if i > 1 or (out[#out] and out[#out].t == "Table") then out:insert(SPACER) end
    out:insert(answer(title .. (i > 1 and ", " .. kind or ""), kind, 0, room))
  end
  return out
end

-- The card a Div draws as, or nil for any other Div. `room` is the width
-- around it, `left` how far a list has indented it; a card inside another
-- sits 100 in from each side.
local function drawn(el, room, nested, left)
  local is = function(class) return el.classes:includes(class) end
  local width, indent = nested and room - 200 or room, left + (nested and 100 or 0)
  local inner = width - 2 * PAD
  if is("question") or is("checkpoint") then
    local question = is("question")
    return card(draw(question and answers(el, inner) or el.content, inner, true), width, indent,
      colours[question and "box-rule" or "checkpoint-rule"], el.attributes.label,
      "QuestionLabel" .. el.attributes.level, question and "FFFFFF" or "000000")
  elseif is("hint") or is("action") then
    local words = pandoc.utils.stringify(el.content:remove(1))
    return card(draw(el.content, inner, true), width, indent, colours[is("hint") and "tip" or "steps"], words)
  elseif is("box") then
    local title, level
    if el.content[1] and el.content[1].t == "Header" then
      local h = el.content:remove(1)
      title, level = pandoc.utils.stringify(h), h.level
    end
    return card(draw(el.content, inner, true), width, indent, colours["box-edge"], title,
      "Heading" .. (level or 3), "FFFFFF")
  end
end

draw = function(blocks, room, nested, left)
  left = left or 0
  local out = pandoc.Blocks({})
  for i, b in ipairs(blocks) do
    local made = b.t == "Div" and drawn(b, room, nested, left)
    if made then
      -- Word joins two tables that touch (D-0179).
      if i > 1 and blocks[i - 1].t == "Table" then out:insert(raw(GAP)) end
      out:extend(made)
    else
      if b.t == "OrderedList" or b.t == "BulletList" then
        for k, item in ipairs(b.content) do b.content[k] = draw(item, room - LIST, true, left + LIST) end
      end
      out:insert(b)
    end
  end
  return out
end

-- D-0230: Tab in a table's last cell adds a row Backspace cannot remove, and
-- every answer space is a last cell. The owner's ruled words, Word file only.
local TAB_HINT = "In Word, Tab in an answer box adds a row: press Ctrl+Z to remove it."

local function name_lines()
  local function cell(width, inside)
    return '<w:tc><w:tcPr><w:tcW w:w="' .. width .. '" w:type="dxa"/></w:tcPr><w:p>' .. inside .. '</w:p></w:tc>'
  end
  local rows = {}
  for _, line in ipairs({ { "Group member 1", "LabName", "Type a name" }, { "Group member 2", "LabName", "Type a name" },
    { "Group member 3", "LabName", "Type a name" }, { "Date", "LabDate", "Type the date" },
    { "Lab Instructor", "LabName", "Type a name" } }) do
    table.insert(rows, '<w:tr>' .. cell(2600, '<w:r><w:rPr><w:b/></w:rPr><w:t>' .. line[1] .. '</w:t></w:r>')
      .. cell(WIDTH - 2600, control(line[1], line[2], line[3])) .. '</w:tr>')
  end
  return raw('<w:tbl><w:tblPr><w:tblW w:w="' .. WIDTH .. '" w:type="dxa"/><w:tblLayout w:type="fixed"/><w:tblCellMar>'
    .. '<w:top w:w="60" w:type="dxa"/><w:left w:w="100" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/>'
    .. '<w:right w:w="100" w:type="dxa"/></w:tblCellMar><w:tblLook w:val="0000"/></w:tblPr><w:tblGrid>'
    .. '<w:gridCol w:w="2600"/><w:gridCol w:w="' .. WIDTH - 2600 .. '"/></w:tblGrid>' .. table.concat(rows)
    .. '</w:tbl><w:p><w:pPr><w:pStyle w:val="BodyText"/></w:pPr><w:r><w:t>' .. TAB_HINT .. '</w:t></w:r></w:p>' .. GAP)
end

function Pandoc(doc)
  if FORMAT ~= "docx" or not doc.meta.report then return nil end
  for _, key in ipairs({ "box-rule", "checkpoint-rule", "box-edge", "tip", "steps" }) do
    if not doc.meta[key] then error("report.lua needs the colour " .. key .. "; tools/downloads.py passes it") end
    colours[key] = pandoc.utils.stringify(doc.meta[key])
  end
  local dir = pandoc.path.directory(pandoc.path.directory(PANDOC_SCRIPT_FILE))
  local fh = assert(io.open(pandoc.path.join({ dir, "answer-prompts.json" }), "rb"))
  local data = pandoc.json.decode(fh:read("a"), false)
  fh:close()
  prompts, listed = data.prompts, data.questions
  local blocks, at = draw(doc.blocks, WIDTH, false), 1
  while blocks[at] and blocks[at].t == "Header" do at = at + 1 end
  blocks:insert(at, name_lines())
  doc.blocks = blocks
  return doc
end
