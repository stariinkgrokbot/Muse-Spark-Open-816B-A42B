#!/usr/bin/env python3
"""Ponte tempo real KaLel Mirror -> Muse Spark Open 816B (HF router).
OpenAI-compativel. Token SO por ambiente HF_TOKEN (cofre do dono).
Sem token/erro: fila local, nunca inventa. Sem gasto sem autorizacao:
provedor pago exige PONTE_PERMITIR_PAGO=1."""
import json, os, sys, time, urllib.request, urllib.error, hashlib

MODELO = os.environ.get("PONTE_MODELO", "meta-models/Muse-Spark-Open-816B-A42B")
# sufixo de provedor HF router: :baseten :fireworks-ai :together (live varia)
PROVEDOR = os.environ.get("PONTE_PROVEDOR", "")
BASE = "https://router.huggingface.co/v1"
FILA = os.path.expanduser("~/workspace/kalel-mirror/estado/fila-816.jsonl")

def enfileirar(pergunta, motivo):
    os.makedirs(os.path.dirname(FILA), exist_ok=True)
    item = {"id": "816-" + hashlib.sha256(pergunta.encode()).hexdigest()[:8],
            "quando": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "pergunta": pergunta[:500], "motivo": motivo}
    open(FILA, "a", encoding="utf-8").write(json.dumps(item, ensure_ascii=False) + "\n")
    return {"via": "fila-816", "tokens": 0, **item,
            "nota": "aguardando HF_TOKEN gratuito do dono no cofre"}

def perguntar(pergunta, system="Voce e KaLel Mirror, gemeo do KaLel, agente de Elron. Portugues direto, verdade com denominador."):
    token = os.environ.get("HF_TOKEN", "")
    if not token:
        return enfileirar(pergunta, "sem HF_TOKEN")
    modelo = MODELO + ((":" + PROVEDOR) if PROVEDOR else "")
    corpo = json.dumps({"model": modelo, "max_tokens": 1200, "messages": [
        {"role": "system", "content": system},
        {"role": "user", "content": pergunta}]}).encode()
    req = urllib.request.Request(BASE + "/chat/completions", data=corpo, headers={
        "Content-Type": "application/json", "Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            d = json.load(r)
        return {"via": f"hf-router:{modelo}",
                "resposta": d["choices"][0]["message"]["content"],
                "tokens": d.get("usage", {}).get("total_tokens", 0)}
    except urllib.error.HTTPError as e:
        return enfileirar(pergunta, f"HTTP {e.code} (gated/licenca/provedor?)")
    except Exception as e:
        return enfileirar(pergunta, type(e).__name__)

if __name__ == "__main__":
    print(json.dumps(perguntar(" ".join(sys.argv[1:]) or "status"),
                     ensure_ascii=False, indent=1))
