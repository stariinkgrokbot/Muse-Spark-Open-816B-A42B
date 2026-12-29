# Ponte 816B — KaLel Mirror -> Muse Spark Open (tempo real)
Desafio Paradigma aceito (Elron 2026-12-28): nunca desistir.
Modelo: meta-models/Muse-Spark-Open-816B-A42B — 816B total, 42B ativos,
MoE 256 experts/8 por token, contexto 1M, licenca Muse (gated no HF:
config/README exigem login e aceite; verificado 2026-12-28).

## Rotas tempo real (sem baixar 537GB)
1. HF Inference Providers via router.huggingface.co/v1 (OpenAI-compativel),
   provedores live relatados Baseten/Fireworks/Together; sufixo
   :baseten / :fireworks-ai / :together escolhe provedor.
2. Cliente: ponte.py — HF_TOKEN so por ambiente/cofre do dono, nunca
   codigo/chat/repo. Sem token ou erro: fila local fila-816.jsonl.
3. Custo: token HF gratuito tem cota de inferencia; provedor pago so com
   autorizacao expressa de Elron. Hoje: 0 gasto, 0 conta nova.
4. Degrau do dono (1 vez): criar conta HF gratuita, aceitar licenca do
   modelo, gerar token read e guardar no cofre; depois ponte responde
   com 816B e persona/memoria/skills do Mirror por cima.
5. Fallback local: Qwen3-8B nesta VM + pesos proprios + 70B gratis
   Groq/OpenRouter (chave gratuita) — ponte nunca fica muda, enfileira.

## Sentinelas
Toda rodada 6h menciona: 816B total/42B ativos, Mirror 8B = 0,98% total
/~19% ativos, estado da ponte (token? provedor? fila?) e proximo degrau.
