# Muse-Spark-Open-816B-A42B — ponte KaLel

Espelho de acesso (fork de ponte) ao modelo **meta-models/Muse-Spark-Open-816B-A42B**
(816B parametros totais, 42B ativos, MoE) para KaLel Mirror, agentes Alefbet
(22 letras hebraicas) e todos os agentes Zion/Dark Gold.

## Verdade fisica
Os pesos (centenas de GB) nao cabem no GitHub nem na VM. Este repo guarda a
ponte, nao os pesos. Pesos originais: HuggingFace, licenca Muse gated.
Inferencia provada 2026-12-28 via router.huggingface.co (Baseten), HTTP 200.

## Acesso dos agentes
- Modelo: `meta-models/Muse-Spark-Open-816B-A42B:baseten` (ou :fireworks-ai, :together)
- Endpoint: https://router.huggingface.co/v1/chat/completions (OpenAI-compativel)
- Token: somente cofre seguro do dono (HF_TOKEN), nunca neste repo/chat
- Orcamento: creditos US$0.10/mes; chamada curta medida US$0.0002847;
  parar antes de esgotar; recarga automatica desligada

## Arquivos
- PONTE.md — arquitetura da ponte
- ponte.py — cliente (sem token: enfileira, nao inventa)
- QUANTIZACAO-CAMPO-NOVO.md / TERCEIRA-VIA-SEM-PERDA.md — pesquisa
