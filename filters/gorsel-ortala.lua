-- Yalnızca görsel(ler)den oluşan paragrafları yatayda ortalar (AGENTS.md §5, §8).
-- Paragrafı bir center ortamına alır; görselin kendisini Quarto'ya bırakır ki
-- Quarto'nun eklediği ölçü/keepaspectratio nitelikleri korunsun.
--
-- Ortalanmayan durumlar:
--  * metin içeren paragraflar (ör. satır içi görsel + yazı),
--  * altyazılı şekiller (ders notu mantığı),
--  * .columns içindeki görseller (metin yanda durur — kullanıcı istisnası).

local function sadece_gorsel(inlines)
  local gorsel_var = false
  for _, c in ipairs(inlines) do
    if c.t == "Image" then
      if c.caption and pandoc.utils.stringify(c.caption) ~= "" then
        return false
      end
      gorsel_var = true
    elseif c.t == "Space" or c.t == "SoftBreak" then
      -- boşluk: yoksay
    else
      return false
    end
  end
  return gorsel_var
end

local function isle(bloklar, sutun_icte)
  local sonuc = {}
  for _, b in ipairs(bloklar) do
    if b.t == "Div" and b.classes:includes("columns") then
      b.content = isle(b.content, true)
      table.insert(sonuc, b)
    elseif b.t == "Div" then
      b.content = isle(b.content, sutun_icte)
      table.insert(sonuc, b)
    elseif b.t == "Para" and not sutun_icte and sadece_gorsel(b.content) then
      table.insert(sonuc, pandoc.RawBlock("latex", "\\begin{center}"))
      table.insert(sonuc, b)
      table.insert(sonuc, pandoc.RawBlock("latex", "\\end{center}"))
    else
      table.insert(sonuc, b)
    end
  end
  return sonuc
end

function Pandoc(doc)
  doc.blocks = isle(doc.blocks, false)
  return doc
end
