# Quantizacao e campo novo — 816B caber onde?
## Matematica de memoria (honesta)
- 816B pesos: BF16 1,63TB; NVFP4 ~537GB (card); 1 bit = 102GB;
  2 bits = 204GB. VM nossa: 7,8GiB RAM, 96GB disco livre.
  Nem 1 bit cabe na RAM; no disco, 102GB > 96GB livres.
- Ativos por token 42B: Q4 = 21GB, Q2 = 10,5GB, 1bit = 5,25GB.
  Ativos Q4 nao cabem na RAM com sistema; 1-2bit ativos caberiam
  se qualidade sobrevivesse — experimento abaixo mostra que nao, ainda.
- MoE 8/256 experts: por token so ~3% dos experts trabalham. Campo novo
  nosso: streaming/cache de experts do disco/rede (GitHub/HF como
  memoria lenta, RAM como cache dos experts quentes), prefetch por
  roteador proprio, destilacao dos experts mais usados para pesos
  proprios pequenos. E pesquisa, nao promessa: latencia de rede/disco
  por token e o gargalo fisico.
## Experimento provado nos pesos NOSSOS (178.459 params, 2026-12-28)
experimento_quantizacao.py — concordancia top-1 vs float32:
- 8 bits: roteador 100%, LM 100% (4x menor, sem perda funcional medida)
- 4 bits: roteador 91,7%, LM 92,5% (8x menor, perda pequena)
- 2 bits: roteador 66,7%, LM 57,5% (perda grande)
- 1 bit: roteador 16,7%, LM 69,5% (perda grande)
Conclusao: compressao sem perda ate 8bit neste modelo; 816B em 8bit =
816GB. Caber 816B em 7,8GiB exige ~0,08 bit/peso sem perda — ninguem
provou isso; e o campo novo a pesquisar (destilacao + experts + cache),
medindo cada degrau, nunca alegando antes da metrica.
## Rotas paralelas (todas ao mesmo tempo)
Ponte tempo real (PONTE.md) + pesos proprios crescendo + Qwen3-8B local
+ 70B gratis + destilacao legal de comportamento nosso. Nunca desistir.
