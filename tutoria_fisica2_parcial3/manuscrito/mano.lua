-- mano.lua: que el texto compuesto con Letra Kevin parezca escrito a mano.
--
-- Al enviar cada página (antes del PDF) recorre sus cajas y, en los glifos de
-- Letra Kevin:
--   * cambia el carácter por una de sus variantes (fuente/variantes_kevin.lua):
--     la misma letra escrita dos veces no sale idéntica. Las variantes tienen el
--     mismo ancho de avance, así que la composición (cortes de línea, página) no cambia;
--   * sube cada letra un poco respecto de la anterior dentro de la palabra (la
--     escritura «se va para arriba») y vuelve a empezar en la palabra siguiente,
--     con un pequeño desnivel al azar entre palabras;
--   * inclina levemente cada renglón y añade un temblor de unas centésimas de mm.
-- Sólo toca yoffset/xoffset y el código del glifo: nada se mueve de su caja.
-- El azar es un generador propio con semilla fija: cada compilación da lo mismo.

local M = {}

local GLYPH = node.id("glyph")
local GLUE = node.id("glue")
local KERN = node.id("kern")
local HLIST = node.id("hlist")
local VLIST = node.id("vlist")
local DISC = node.id("disc")
local PT = 65536

-- parámetros en puntos (el texto va a 12 pt)
M.p = {
  paso_min = 0.07, paso_max = 0.17,  -- subida de cada letra respecto de la anterior
  palabra = 0.30,                    -- desnivel al azar de cada palabra (±)
  temblor = 0.10,                    -- temblor vertical de cada letra (±)
  xtemblor = 0.06,                   -- temblor horizontal (±)
  linea_min = -0.4, linea_max = 1.0, -- subida del renglón entero (sobre 400 pt)
  variante = 0.65,                   -- probabilidad de usar una variante
  espacio = 0.9,                     -- variación del espacio entre palabras (±)
  margen = 1.6,                      -- el renglón no empieza siempre en el mismo sitio (±)
  renglon = 0.7,                     -- renglón un poco más arriba o más abajo (±)
}

local variantes = {}
local cache = {}
local semilla = 1204

local function azar()
  semilla = (semilla * 1103515245 + 12345) % 2147483648
  return semilla / 2147483648
end

local function unif(a, b)
  return a + (b - a) * azar()
end

function M.cargar(ruta)
  variantes = dofile(ruta)
end

local function caracteres(fid)
  local v = cache[fid]
  if v == nil then
    v = false
    local f = (fonts and fonts.hashes and fonts.hashes.identifiers
               and fonts.hashes.identifiers[fid]) or font.getfont(fid)
    if f then
      local nombre = (f.properties and f.properties.fullname) or f.fullname or f.name or ""
      local arch = (f.properties and f.properties.filename) or f.filename or ""
      if nombre:find("LetraKevin") or nombre:find("Letra Kevin") or arch:find("LetraKevin") then
        v = f.characters
      end
    end
    cache[fid] = v
  end
  return v
end

local procesar_v

-- lista horizontal: base = desplazamiento heredado (sp), pend = subida por sp
local function procesar_h(n, base, pend)
  local p = M.p
  local x = 0
  local en_palabra, k, w0, paso = false, 0, 0, 0
  while n do
    local id = n.id
    if id == GLYPH then
      local chars = caracteres(n.font)
      if chars then
        if not en_palabra then
          en_palabra, k = true, 0
          w0 = unif(-p.palabra, p.palabra) * PT
          paso = unif(p.paso_min, p.paso_max) * PT
        end
        local alts = variantes[n.char]
        if alts and azar() < p.variante then
          local c = alts[1 + math.floor(azar() * #alts)]
          if chars[c] then n.char = c end
        end
        local dy = base + pend * x + w0 + k * paso + unif(-p.temblor, p.temblor) * PT
        n.yoffset = (n.yoffset or 0) + math.floor(dy + 0.5)
        n.xoffset = (n.xoffset or 0) + math.floor(unif(-p.xtemblor, p.xtemblor) * PT + 0.5)
        k = k + 1
      end
      x = x + (n.width or 0)
    elseif id == GLUE then
      en_palabra = false
      local st = n.subtype
      if (st == 0 or st == 13 or st == 14) and (n.width or 0) > 0 then
        n.width = n.width + math.floor(unif(-p.espacio, p.espacio) * PT + 0.5)
      end
      x = x + (n.width or 0)
    elseif id == KERN then
      x = x + (n.kern or 0)
    elseif id == HLIST or id == VLIST then
      -- una fórmula o caja dentro del renglón sigue la altura que lleva la palabra
      local b = base + pend * x + (en_palabra and (w0 + k * paso) or 0)
      if n.head then
        if id == HLIST then procesar_h(n.head, b, 0) else procesar_v(n.head, b) end
      end
      x = x + (n.width or 0)
    elseif id == DISC then
      for _, campo in ipairs({ "pre", "post", "replace" }) do
        local l = n[campo]
        if l then procesar_h(l, base + pend * x, 0) end
      end
    end
    n = n.next
  end
end

procesar_v = function(n, base)
  local p = M.p
  while n do
    if n.id == HLIST and n.head then
      local pend = unif(p.linea_min, p.linea_max) * PT / (400 * PT)
      if n.width > 150 * PT then  -- sólo renglones (no numeradores, celdas, etc.)
        n.shift = (n.shift or 0) + math.floor(unif(-p.margen, p.margen) * PT + 0.5)
      end
      procesar_h(n.head, base + unif(-p.renglon, p.renglon) * PT, pend)
    elseif n.id == VLIST and n.head then
      procesar_v(n.head, base)
    end
    n = n.next
  end
end

-- Pluma de grosor fijo. Letra Kevin Trazo está hecha con una pluma fina (p0 unidades
-- por cada 1000); a cada tamaño de letra se le añade en el PDF un trazo (modo 2: relleno
-- + contorno) de ancho  T - p0·tamaño/1000, de modo que el trazo visible mide T a
-- cualquier tamaño: títulos, subíndices, integrales grandes y paréntesis altos.
local BP = 72 / 72.27            -- pt de TeX -> bp del PDF
local ANCHO_PDF = 72.27 / 72000  -- el PDF recibe ancho·ANCHO_PDF (medido)

function M.pluma(T, p0)
  M.T, M.p0 = T, p0
  luatexbase.add_to_callback("luaotfload.patch_font", function(t)
    local n = (t.name or "") .. ((t.properties and t.properties.filename) or "")
    if n:find("LetraKevinTrazo") then
      local tam = t.size / PT * BP
      local extra = math.max(T * BP - p0 / 1000 * tam, 0.02)
      t.mode = 2
      t.width = math.floor(extra / ANCHO_PDF + 0.5)
    end
  end, "mano.pluma")
end

-- ---------------------------------------------------------------------------
-- Rayas a mano alzada: cada regla fina (fracciones, raíces, subrayados, rayas de
-- tabla) se cambia por una caja de las mismas medidas con un trazo dibujado en el
-- PDF: ondula suavemente, se inclina un poco y sus extremos no caen exactos.
local RULE = node.id("rule")
local RUNNING = -1073741824
local function fmt(v) return string.format("%.3f", v) end

local function trazo(w, h, d)
  local wpt, yc = w / PT, (h - d) / 2 / PT
  local grosor = math.min(math.max((h + d) / PT, 0.55), 1.1)
  local a1 = math.min(math.max(0.004 * wpt, 0.07), 0.75)
  local l1 = math.max(wpt * unif(0.7, 1.6), 6)
  local a2 = math.min(0.13, 0.02 * wpt)
  local l2 = unif(18, 35)
  local f1, f2 = unif(0, 6.283), unif(0, 6.283)
  local incl = unif(-1, 1) * math.min(0.008 * wpt, 1.3)
  local x0 = unif(-0.5, 0.3) * math.min(1, wpt / 8)
  local x1 = wpt + unif(-0.3, 0.6) * math.min(1, wpt / 8)
  local pasos = math.max(2, math.floor((x1 - x0) / 2))
  local t = {}
  for i = 0, pasos do
    local x = x0 + (x1 - x0) * i / pasos
    local y = yc + a1 * math.sin(6.283 * x / l1 + f1) + a2 * math.sin(6.283 * x / l2 + f2)
              + incl * (x / math.max(wpt, 1) - 0.5)
    t[#t + 1] = fmt(x * BP) .. " " .. fmt(y * BP) .. (i == 0 and " m" or " l")
  end
  local lit = node.new("whatsit", "pdf_literal")
  lit.mode = 0
  lit.data = "q 0 G 1 J 1 j " .. fmt(grosor * BP) .. " w " .. table.concat(t, " ") .. " S Q"
  local k = node.new("kern")
  k.kern = w
  local caja = node.new("hlist")
  caja.width, caja.height, caja.depth = w, h, d
  caja.head = node.insert_after(lit, lit, k)
  return caja
end

local function rayas(head, ancho, vertical)
  local n = head
  while n do
    local sig = n.next
    if n.id == RULE then
      local w, h, d = n.width, n.height, n.depth
      if vertical and w == RUNNING then w = ancho end
      if w ~= RUNNING and h ~= RUNNING and d ~= RUNNING and w > 2 * PT
         and (h + d) > 0 and (h + d) <= 1.6 * PT then
        local caja = trazo(w, h, d)
        head = node.insert_before(head, n, caja)
        head = node.remove(head, n)
        node.free(n)
      end
    elseif (n.id == HLIST or n.id == VLIST) and n.head then
      n.head = rayas(n.head, n.width, n.id == VLIST)
    end
    n = sig
  end
  return head
end

function M.pagina(nbox)
  local b = tex.getbox(nbox)
  if not b or not b.head then return end
  b.head = rayas(b.head, b.width, b.id == VLIST)
  if b.id == VLIST then procesar_v(b.head, 0) else procesar_h(b.head, 0, 0) end
  -- uniones y puntas redondas en el contorno de la letra (como una pluma de punta redonda)
  local lit = node.new("whatsit", "pdf_literal")
  lit.mode = 1
  lit.data = "1 j 1 J"
  b.head = node.insert_before(b.head, b.head, lit)
end

return M
