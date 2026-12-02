"""Termostato Coral (demo) · firmware simulado. Lee la configuración YAML, simula el sensor y publica por MQTT.
No controla ningún equipo real: existe para que el kit CRA tenga un producto con dependencias reales que inventariar."""
from __future__ import annotations

import json
import random

import yaml  # PyYAML: versión fijada en requirements.txt (la v1.1.0 del ejemplo siembra una versión vulnerable)

CONFIG_POR_DEFECTO = "dispositivo: coral-01\nintervalo_s: 30\nconsigna_c: 23\nbroker: mqtt.coral.test\n"


def cargar_config(texto: str = CONFIG_POR_DEFECTO) -> dict:
    return yaml.safe_load(texto)


def lectura(config: dict, semilla: int = 7) -> dict:
    rnd = random.Random(semilla)
    t = round(config["consigna_c"] + rnd.uniform(-1.5, 1.5), 1)
    return {"dispositivo": config["dispositivo"], "temperatura_c": t, "rele": "on" if t > config["consigna_c"] else "off"}


if __name__ == "__main__":
    print(json.dumps(lectura(cargar_config()), ensure_ascii=False))
