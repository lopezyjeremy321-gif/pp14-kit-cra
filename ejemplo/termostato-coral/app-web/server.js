// Termostato Coral (demo) · panel web ficticio. Solo existe para tener dependencias reales que el kit CRA pueda inventariar.
"use strict";
const express = require("express");
const helmet = require("helmet");
const { z } = require("zod");

const app = express();
app.use(helmet());
app.use(express.json());

const estado = { temperatura: 24.5, consigna: 23, modo: "frio" };
const Consigna = z.object({ consigna: z.number().min(16).max(30) });

app.get("/api/estado", (_req, res) => res.json(estado));
app.post("/api/consigna", (req, res) => {
  const r = Consigna.safeParse(req.body);
  if (!r.success) return res.status(400).json({ error: "consigna fuera de rango (16-30 °C)" });
  estado.consigna = r.data.consigna;
  return res.json(estado);
});

if (require.main === module) app.listen(4649, "127.0.0.1", () => console.log("Termostato Coral (demo) en http://127.0.0.1:4649"));
module.exports = app;
