-- Pictures and drawn figures in every output (four-items call 4.3; D-0117,
-- D-0118).
--
-- A picture (S12) is the original's file at Word's size and crop: its
-- `width` and `height` are Word's, in inches, and `crop` is Word's srcRect
-- (left, top, right, bottom, in thousandths of a percent). On a page it is
-- written as an <img> here, so Quarto never makes it a figure with its alt
-- text as a caption: the lab page runs this filter at `pre-ast`, before
-- Quarto's own figures (probed 2026-10-08). A cropped picture sits in a
-- span that shows only Word's part of it. In Word, Pandoc sizes it from the
-- same attributes, and tools/downloads.py writes the crop into the file.
--
-- A drawn figure (S13, class `drawn`) is made by the build (tools/media.py):
-- on a page its SVG is written inline, so its labels are text a screen
-- reader and find-in-page reach (D-0117, call 3); in Word it is the PNG
-- made from that SVG, at the SVG's size, its alt text Word's for the figure
-- and for each picture in it. A figure's `label` (D-0166) names the whole:
-- on a page the SVG becomes a group with that name, so a screen reader
-- hears what the drawing's arrows and shapes show before the pictures'
-- own alt text; in Word it leads the PNG's alt text. A figure with no
-- `drawings` is an SVG written by hand and committed (D-0229 (5)); it is
-- placed the same way, and its `label` is its whole description.
--
-- A table (D-0130) is wrapped, in HTML only, in a `table-scroll` box the
-- theme scrolls sideways, so a table wider than a phone (PH 211 Lab 2's
-- eleven columns) scrolls in its box and the page itself never does (WCAG
-- 1.4.10); the box takes the keyboard's focus so the scroll is reachable
-- without a pointer (2.1.1). Word gets the table as Pandoc writes it.
--
-- A link to a lab's own file (front matter `files:`, D-0165) points at the
-- file's published address under `library-url` in every output, page and
-- download alike, so a saved Word, HTML or PDF file still reaches it.
--
-- A link to another converted document's section, `<id>#<identifier>`
-- (D-0190), points at that page under `library-url` the same way. Its
-- identifier is written on the target's heading; tests/test_lab_handbook.py
-- fails on a link to an unknown document or identifier.
--
-- Metadata: `media-dir`, the folder holding the lab's built media (needed
-- for a figure), `media-prefix`, put before a picture's path on a page
-- that sits below the media folder's parent ("../" on labs/<id>/modern/),
-- and `library-url`, the library's address (render.LIBRARY_URL).
--
-- No Word file names the folder it was built in (D-0177): `media-dir` is
-- an absolute path, so a Word file drops it once read (Pandoc writes a
-- field it has no core property for as a custom one), and a figure's PNG
-- keeps the source's relative path, found through `--resource-path` like
-- a picture's (Pandoc writes an image's path into its inner `descr`).

local prefix, dir, url = "", nil, nil

local function escape(s)
  return (s:gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"):gsub('"', "&quot;"))
end

local function basename(path)
  return path:match("([^/\\]+)$")
end

local function read(path)
  local fh = io.open(path, "rb")
  if not fh then error("media.lua: no file " .. path .. "; tools/media.py builds a lab's media") end
  local text = fh:read("a")
  fh:close()
  return text
end

local function figure_file(el)
  if not dir then error("media.lua: a drawn figure needs media-dir") end
  return dir .. "/" .. basename(el.src)
end

local function inches(value, what)
  local n = value and tonumber(value:match("^([%d.]+)in$"))
  if not n then error("media.lua: a picture's " .. what .. " is Word's, in inches: " .. tostring(value)) end
  return n
end

local function picture_html(el)
  local alt = escape(pandoc.utils.stringify(el.caption))
  local src = escape(prefix .. el.src)
  local w = inches(el.attributes.width, "width") * 96
  local h = inches(el.attributes.height, "height") * 96
  local crop = el.attributes.crop
  -- Word's shape, even where it differs from the file's (aspect-ratio).
  if not crop then
    return string.format('<img src="%s" alt="%s" width="%d" height="%d" style="aspect-ratio:%.2f/%.2f">',
      src, alt, math.floor(w + 0.5), math.floor(h + 0.5), w, h)
  end
  local l, t, r, b = crop:match("^(%d+) (%d+) (%d+) (%d+)$")
  if not l then error("media.lua: crop is Word's srcRect, four integers: " .. crop) end
  l, t, r, b = l / 100000, t / 100000, r / 100000, b / 100000
  local sx, sy = 1 - l - r, 1 - t - b
  -- Word stretches the part it keeps to its size; percentages of the span,
  -- so the crop holds as the column narrows.
  return string.format(
    '<span class="picture-crop" style="width:%.2fpx;aspect-ratio:%.2f/%.2f">'
      .. '<img src="%s" alt="%s" style="width:%.4f%%;height:%.4f%%;left:-%.4f%%;top:-%.4f%%"></span>',
    w, w, h, src, alt, 100 / sx, 100 / sy, 100 * l / sx, 100 * t / sy)
end

local function figure_docx(el)
  local svg = read(figure_file(el))
  local w, h = svg:match('<svg[^>]-width="([%d.]+)" height="([%d.]+)"')
  local alts = { el.attributes.label or "", pandoc.utils.stringify(el.caption) }
  for alt in svg:gmatch('class="figure%-picture"[^>]-data%-alt="([^"]*)"') do
    table.insert(alts, alt)
  end
  local alt = table.concat(alts, " "):gsub("&quot;", '"'):gsub("&lt;", "<"):gsub("&gt;", ">")
    :gsub("&#x27;", "'"):gsub("&amp;", "&"):gsub("^%s+", ""):gsub("%s+$", "")
  return pandoc.Image({ pandoc.Str(alt) }, (el.src:gsub("%.svg$", ".png")), "",
    pandoc.Attr("", {}, { { "width", w .. "px" }, { "height", h .. "px" } }))
end

return {
  {
    Meta = function(meta)
      if meta["media-prefix"] then prefix = pandoc.utils.stringify(meta["media-prefix"]) end
      if meta["media-dir"] then dir = pandoc.utils.stringify(meta["media-dir"]) end
      if meta["library-url"] then url = pandoc.utils.stringify(meta["library-url"]) end
      if FORMAT == "docx" then
        meta["media-dir"] = nil
        return meta
      end
    end,
  },
  {
    Image = function(el)
      local drawn = el.classes:includes("drawn")
      if FORMAT:match("html") then
        if drawn then
          local svg = read(figure_file(el)):gsub("^%s*<%?xml[^>]*>%s*", ""):gsub("%s+$", "")
          local label = el.attributes.label
          if label then
            svg = svg:gsub("^<svg ", '<svg role="group" aria-label="' .. escape(label):gsub("%%", "%%%%") .. '" ', 1)
          end
          return pandoc.RawInline("html", svg)
        end
        return pandoc.RawInline("html", picture_html(el))
      elseif FORMAT == "docx" and drawn then
        return figure_docx(el)
      end
    end,
    Link = function(el)
      local id = el.target:match("^([%w%-]+)%-media/[^/]+$")
      if id then
        if not url then error("media.lua: a link to a lab's file needs library-url: " .. el.target) end
        el.target = url .. "labs/" .. id .. "/" .. el.target
        return el
      end
      local doc, ident = el.target:match("^([%w%-]+)#([%w%-_]+)$")
      if doc then
        if not url then error("media.lua: a link to a document needs library-url: " .. el.target) end
        el.target = url .. "labs/" .. doc .. "/modern/#" .. ident
        return el
      end
    end,
    Table = function(el)
      if FORMAT:match("html") then
        return pandoc.Div({ el }, pandoc.Attr("", { "table-scroll" }, { tabindex = "0" }))
      end
    end,
  },
}
