-- The label words of a tip and a step list (D-0216 (1) and (2), D-0223 (1)):
-- "Tip" first in every `::: hint` and "Things to do" first in every
-- `::: action`, written as real text so the page, a screen reader, a copy
-- and the Word and HTML downloads all carry them. No handout's Markdown
-- holds the words (D-0168). On the page the theme draws the word as the
-- block's tab (`.block-label`, themes/modern.css); in Word it is a plain
-- paragraph above the list, in the body style.

local WORDS = { hint = "Tip", action = "Things to do" }

function Div(el)
  for class, words in pairs(WORDS) do
    if el.classes:includes(class) then
      el.content:insert(1, pandoc.Div({ pandoc.Plain(words) },
        pandoc.Attr("", { "block-label" })))
      return el
    end
  end
end
