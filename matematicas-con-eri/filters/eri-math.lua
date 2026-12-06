-- Abreviaturas matemáticas de Matemáticas con Eri.
-- Expande comandos completos en nodos Math de Pandoc, para HTML y PDF.
local macros = {
  Spec = "\\operatorname{Spec}", Hom = "\\operatorname{Hom}",
  Ext = "\\operatorname{Ext}", Tor = "\\operatorname{Tor}",
  Pic = "\\operatorname{Pic}", Gal = "\\operatorname{Gal}",
  OO = "\\mathcal{O}", AA = "\\mathbb{A}", PP = "\\mathbb{P}",
  ZZ = "\\mathbb{Z}", QQ = "\\mathbb{Q}", RR = "\\mathbb{R}",
  CC = "\\mathbb{C}", NN = "\\mathbb{N}", FF = "\\mathbb{F}",
  id = "\\operatorname{id}", ker = "\\ker", coker = "\\operatorname{coker}",
  im = "\\operatorname{im}", rank = "\\operatorname{rank}",
  dim = "\\dim", colim = "\\operatorname{colim}",
  Aut = "\\operatorname{Aut}", End = "\\operatorname{End}",
  et = "\\mathrm{\\acute{e}t}", Gm = "\\mathbb{G}_m"
}
function Math(el)
  el.text = el.text:gsub("\\([A-Za-z]+)", function(name)
    return macros[name] or ("\\" .. name)
  end)
  return el
end
