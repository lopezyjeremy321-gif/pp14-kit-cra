// Reloj de reporte CRA (art. 14): misma lógica que kitcra/plazos.py (los tests comparan ambas con node).
// Calcula en el navegador; no se envía nada a ningún servidor. Ayuda de cálculo, no asesoría legal.
"use strict";
const KitCRA = (() => {
  const INICIO_REPORTE = Date.UTC(2026, 8, 11);
  const H = 3600 * 1000;
  const dt = (iso) => {
    if (!iso) return null;
    let s = String(iso).trim().replace("Z", "+00:00");
    if (!/[+-]\d\d:\d\d$/.test(s)) s += "+00:00";
    if (/^\d{4}-\d\d-\d\d\+/.test(s)) s = s.replace("+", "T00:00:00+");
    const t = Date.parse(s);
    if (Number.isNaN(t)) throw new Error("fecha inválida: " + iso);
    return t;
  };
  const iso = (t) => (t === null ? null : new Date(t).toISOString().slice(0, 16) + "Z");
  const sumarMes = (t) => {
    const d = new Date(t);
    let y = d.getUTCFullYear(), m = d.getUTCMonth() + 1;
    if (m === 12) { y += 1; m = 0; }
    const ultimo = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return Date.UTC(y, m, Math.min(d.getUTCDate(), ultimo), d.getUTCHours(), d.getUTCMinutes(), d.getUTCSeconds());
  };
  function plazos(tipo, conocimiento, notificacionEnviada, correccion) {
    if (tipo !== "vulnerabilidad" && tipo !== "incidente") throw new Error("tipo inválido");
    const t0 = dt(conocimiento);
    const alerta = t0 + 24 * H, notif = t0 + 72 * H;
    let final, base;
    if (tipo === "vulnerabilidad") {
      const c = dt(correccion);
      final = c === null ? null : c + 14 * 24 * H;
      base = "correccion+14d";
    } else {
      const n = dt(notificacionEnviada);
      final = sumarMes(n === null ? notif : n);
      base = "notificacion+1mes";
    }
    const avisos = [];
    if (t0 < INICIO_REPORTE) avisos.push("antes_de_aplicacion");
    if (tipo === "vulnerabilidad" && final === null) avisos.push("final_pendiente_de_correccion");
    return { tipo, conocimiento: iso(t0), alerta_temprana: iso(alerta), notificacion: iso(notif), informe_final: iso(final), base_final: base, avisos };
  }
  return { plazos, sumarMes: (s) => iso(sumarMes(dt(s))) };
})();
if (typeof module !== "undefined") module.exports = KitCRA;

if (typeof document !== "undefined") {
  const f = document.getElementById("reloj");
  if (f) {
    const tx = JSON.parse(document.getElementById("datos-reloj").textContent);
    const lang = document.documentElement.lang === "es" ? "es" : "en";
    const bonito = (s) => {
      if (!s) return tx.pendiente;
      const d = new Date(s.replace("Z", ":00Z"));
      return d.toLocaleString(lang === "es" ? "es-ES" : "en-GB", { timeZone: "UTC", weekday: "short", day: "numeric", month: "short", year: "numeric", hour: "2-digit", minute: "2-digit" }) + " UTC";
    };
    const pintar = () => {
      const d = new FormData(f);
      const tipo = d.get("tipo");
      document.getElementById("campo-correccion").hidden = tipo !== "vulnerabilidad";
      document.getElementById("campo-notif").hidden = tipo !== "incidente";
      let r;
      try {
        r = KitCRA.plazos(tipo, d.get("conocimiento"), d.get("notif") || null, d.get("correccion") || null);
      } catch (e) {
        document.getElementById("r-aviso").textContent = tx.invalida;
        return;
      }
      document.getElementById("r-alerta").textContent = bonito(r.alerta_temprana);
      document.getElementById("r-notif").textContent = bonito(r.notificacion);
      document.getElementById("r-final").textContent = bonito(r.informe_final);
      document.getElementById("r-base").textContent = tx[r.base_final];
      document.getElementById("r-aviso").textContent = r.avisos.map((a) => tx[a]).join(" ");
    };
    f.addEventListener("input", pintar);
    f.addEventListener("change", pintar);
    f.addEventListener("submit", (e) => e.preventDefault());
    pintar();
  }
}
