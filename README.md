# 🗣️ English Practice

**Parceira de conversação em inglês com IA — voz nos dois sentidos, correção a cada fala, trilhas de gramática e vídeos, e um modo infantil em forma de viagem pelo espaço.**

- 🔗 **App:** [tony-english-practice.streamlit.app](https://tony-english-practice.streamlit.app) (acesso por convite, login com Google)
- 👤 **Autor:** José Anthony Reis Lopes (Tony), analista de Tesouraria e Data Analytics, construindo com Python, dados e IA

---

## Por que este projeto existe

Sou aluno de inglês nível B1. As aulas cobrem bem a gramática, mas faltava o que mais pesa no dia a dia: **montar frases na hora e entender o inglês falado**. Testei aplicativos prontos e nenhum tinha o formato que eu queria. Então construí o meu, sob medida para essas duas dificuldades — e depois abri para a família, com um modo próprio para crianças.

## Destaques

| Recurso | O que faz |
|---|---|
| 🎧 **Conversa por voz mãos-livres** | Toque uma vez no microfone: o app percebe quando você termina de falar, responde em voz e volta a ouvir. |
| ✏️ **Correção natural** | Quando você erra, a parceira confirma "*Do you mean…?*" e segue a conversa. Uma caixa ao lado explica em português. |
| 🏁 **Resumo da sessão** | Erros recorrentes, frases para levar, vocabulário novo e foco da próxima vez (em PDF). |
| 💸 **Custo quase zero** | Voz em serviços gratuitos primeiro; o pago só entra se o grátis falhar — e o painel mostra quando isso aconteceu. |
| 🚀 **Modo infantil** | Cada exercício é um planeta real, com missões no formato Cambridge Starters, robô Bip, estrelas, álbum e corrida. |
| 👨‍👩‍👧 **Conta da família** | O responsável cria a conta, define PIN, limites e metas, e recebe o resumo da semana por Telegram ou e-mail. |

## O que o app faz

### Perfil adulto (tema Londres)
- **Falar** — 5 cenários (Dia a dia, Trabalho, Intercâmbio/viagem, Assuntos e Conversa livre) com 23 situações ilustradas, incluindo mercado financeiro, câmbio, tesouraria e dados, tecnologia e IA.
- **3 modos de conversa** — mãos-livres, apertar para falar e **ao vivo** (chamada em tempo real pelo Gemini Live, no plano grátis, com limite diário de minutos).
- **5 níveis** — Infantil, Iniciante (A1), Básico (A2), Intermediário (B1) e Avançado (B2+). O nível muda vocabulário, tamanho das respostas, rigor das correções e ritmo da voz.
- **Aprender**
  - *Gramática por nível*: trilha numerada pela progressão do Quadro Europeu (CEFR). Cada exercício é criado pela IA uma vez e fica salvo, então o nº 5 é o mesmo para todos do mesmo nível.
  - *Vídeos*: playlists públicas do YouTube importadas por nível; a IA assiste uma vez, guarda o resumo e faz perguntas novas a cada sessão.
  - *Tradutor* EN↔PT por texto ou voz, e *Revisar frase* com selo de naturalidade, gramática, versão literal, alternativas e **teste de pronúncia** palavra a palavra.
  - *Corrida e Desafio Relâmpago* com amigos.
- **Interface em inglês** (opcional) para imersão.

### Perfil infantil (tema Espaço)
- **Galáxias com planetas reais** — Sistema Solar, exoplanetas da Via Láctea (Proxima b, TRAPPIST-1e, Kepler-452b…) e Andrômeda. Tocar no planeta dá um mergulho com zoom e abre a trilha de paradas.
- **Missões no formato Cambridge Young Learners (Starters)** — ouça e escolha, olhe e leia, complete a frase, escreva a palavra. Instruções em português no começo e em inglês aos poucos.
- **Robô Bip** — conversa por voz em fases, traduz e fala ao toque.
- **Motivação** — estrelas, sequência de dias, Loja do Bip, álbum de figurinhas, metas da semana com prêmio, Corrida Espacial e recados em inglês com frases prontas (só entre crianças amigas).
- **Segurança** — limites de tempo e de galáxias por dia, regras de conteúdo em todas as conversas, área dos pais protegida por PIN e nenhuma conversa livre entre adultos e crianças.

### Administração
- Liberar pessoas e famílias, travar nível, limites diários e minutos ao vivo.
- Para cada pessoa e cada serviço: usar a chave do dono, uma chave própria (guardada criptografada) ou desligar.
- **📊 Uso e histórico**: qual IA foi usada em cada etapa, falhas e trocas de serviço, custo estimado e alerta se o serviço pago entrou.

## Arquitetura

```mermaid
flowchart LR
    U[📱 Navegador<br/>iPhone · Mac · tablet] -->|login Google| S[Streamlit Cloud<br/>app.py]
    S --> C[Claude<br/>conversa, correção, resumo, exercícios]
    S --> STT[Ouvir<br/>Groq → Gemini → OpenAI]
    S --> TTS[Falar<br/>Edge → Gemini → OpenAI → gTTS]
    S --> L[Gemini Live<br/>modo ao vivo]
    S --> DB[(Neon Postgres<br/>uso, sessões, progresso)]
    GH[GitHub Actions] -->|a cada 6 h| S
    GH -->|toda segunda| N[Resumo semanal<br/>Telegram · e-mail]
    N --> DB
```

| Camada | Tecnologia |
|---|---|
| Interface | Streamlit (Python) + componentes próprios em JavaScript (microfone contínuo em WAV 16 kHz, navegação, galáxia) |
| Conversa e correções | Claude Haiku 5.5 (rápido e barato) · Resumo: Claude Sonnet 5.5 |
| Ouvir (fala → texto) | Groq Whisper → Gemini → OpenAI, nessa ordem |
| Falar (texto → voz) | Edge TTS (grátis) → Gemini TTS → OpenAI TTS → gTTS |
| Tempo real | Gemini Live, com token temporário gerado no servidor (a chave nunca vai ao navegador) |
| Dados | Neon Postgres — tabelas criadas pelo próprio app |
| Login | Google OpenID Connect nativo do Streamlit + lista de acesso |
| Automação | GitHub Actions: mantém o app acordado e envia o resumo semanal |

Mais detalhes em [`docs/ARQUITETURA.md`](docs/ARQUITETURA.md).

## Custos

Por estimativa, cada fala da parceira custa cerca de **US$ 0,0002** no Claude Haiku (valor conferido no registro de uso); uma sessão de 30 minutos com resumo fica perto de **US$ 0,02**. A voz sai de graça enquanto os serviços gratuitos responderem. O serviço pago de voz tem crédito pré-pago, sem recarga automática, e o modo ao vivo nunca usa o serviço pago.

## Segurança e privacidade
- Nenhuma chave no código: tudo fica nos *Secrets* do Streamlit e do GitHub.
- Repositório público só com código; o acesso ao app exige login e convite.
- Chaves próprias de usuários são guardadas criptografadas.
- Conta infantil só com autorização do responsável, que vê quais dados vão para quais serviços e pode apagar as conversas.

## Estrutura do repositório

```
app.py                  fluxo principal e telas
ui.py                   visual: temas Londres, Espaço e clássico
config.py               modelos, vozes, níveis e limites — ajuste aqui
prompts.py              cenários, situações e prompts da parceira
syllabus.py             programa de gramática por nível (CEFR / Cambridge)
services/
  llm.py                Claude (conversa, correções, resumo)
  voice.py              voz com reserva (grátis primeiro)
  voice_chat.py         microfone mãos-livres no navegador
  live.py               modo ao vivo (Gemini Live)
  learn.py              tradutor, exercícios e perguntas de vídeo
  pronounce.py          teste de pronúncia
  db.py                 banco (uso, sessões, falas, progresso)
  users.py · family.py  acesso, limites, chaves e conta da família
  galaxy.py · space.py  mapa e catálogo do modo infantil
  rewards.py · album.py · goals.py · compete.py   estrelas, álbum, metas e corrida
  report.py · notify.py resumo semanal e envio (Telegram / e-mail)
  nav.py · i18n.py      menu e interface em inglês
scripts/                tarefas do GitHub Actions
static/                 logo, ícones e ilustrações (WebP)
docs/                   arquitetura, configuração e histórico
```

## Rodar ou publicar
O passo a passo (Streamlit Cloud, chaves, login Google, Telegram e e-mail) está em [`docs/CONFIGURACAO.md`](docs/CONFIGURACAO.md).

## Histórico
Linha do tempo das versões em [`docs/HISTORICO.md`](docs/HISTORICO.md).

## Próximas ideias
"Repita comigo" · interromper a parceira enquanto ela fala · caderno de frases com revisão · gráfico de evolução · bot no Telegram · avatar em vídeo.

---

<sub>Construído com a ajuda do Claude (Anthropic). Ilustrações originais geradas com IA; nenhum personagem de marca. Vídeos exibidos a partir de playlists públicas do YouTube, sem cópia de conteúdo.</sub>
