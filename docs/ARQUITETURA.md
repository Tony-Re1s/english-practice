# Arquitetura

## Visão geral

O app é um único projeto **Streamlit** (Python) publicado no Streamlit Community Cloud. A lógica fica em `app.py` e nos módulos de `services/`; o visual em `ui.py`; e as partes que precisam rodar no navegador (microfone contínuo, menu, mapa da galáxia, sons) são componentes próprios em HTML/JavaScript embutidos nos módulos.

```mermaid
sequenceDiagram
    participant N as Navegador
    participant A as App (Streamlit)
    participant O as Ouvir (Groq/Gemini/OpenAI)
    participant C as Claude
    participant F as Falar (Edge/Gemini/OpenAI/gTTS)
    participant B as Neon Postgres
    N->>A: áudio WAV 16 kHz (fim da fala detectado no navegador)
    A->>O: transcrever (tenta o grátis primeiro)
    O-->>A: texto
    A->>C: histórico + nível + cenário
    C-->>A: resposta estruturada (fala, correção, sugestões, encerrar?)
    A->>F: sintetizar a fala no ritmo do nível
    F-->>A: áudio
    A->>B: registra etapa, serviço, modelo, custo e falhas
    A-->>N: toca a resposta e volta a ouvir
```

## Decisões principais

| Decisão | Por quê |
|---|---|
| **Streamlit + GitHub** | Publicar sem servidor próprio e sem instalar nada no Mac; cada `git push` atualiza o app. |
| **Repositório público, segredos fora** | O plano grátis permite só um app privado por conta. O código é público; chaves ficam nos Secrets e o acesso exige login. |
| **Cadeia de reserva na voz** | Pagar só quando o grátis falhar. Cada troca de serviço fica registrada e aparece no painel de uso. |
| **Gravar em WAV 16 kHz no navegador** | O navegador gravava em webm/mp4 e alguns serviços recusavam (erro 400). WAV é aceito por todos. |
| **Claude com resposta estruturada** | Uma única chamada devolve a fala, a correção, as ideias de resposta e se a pessoa pediu para encerrar. |
| **Haiku na conversa, Sonnet no resumo** | Conversa rápida e barata; o resumo, que roda uma vez por sessão, ganha mais qualidade. |
| **Exercícios gerados uma vez e salvos** | Todos do mesmo nível fazem o mesmo nº 5; dá para combinar metas e comparar resultados, e o custo não se repete. |
| **Vídeos lidos uma vez pelo Gemini** | O plano grátis tem limite diário de horas de vídeo; o resumo salvo alimenta perguntas novas a cada sessão. |
| **Gemini Live com token temporário** | Tempo real sem expor a chave no navegador e sem nunca cair no serviço pago. |
| **Imagens em WebP** | Temas imersivos sem pesar: cada pessoa só baixa o tema que usa. |
| **Tabelas criadas pelo app** | Sem migração manual: ao subir uma versão nova, o app cria o que faltar. |

## Banco de dados (Neon Postgres)

| Tabela | Guarda |
|---|---|
| `ep_usage` | Cada chamada de IA: etapa, serviço, modelo, custo estimado, falhas e trocas |
| `ep_sessions` · `ep_turns` | Conversas, falas, correções e resumos |
| `ep_users` | Pessoas liberadas, nível, limites e chaves próprias (criptografadas) |
| `ep_prefs` | Preferências e dados da conta da família (PIN com hash, limites, metas, resumo) |
| `ep_exercises` · `ep_exercise_done` | Exercícios gerados por nível e quem concluiu, com nota |
| `ep_videos` · `ep_video_done` | Vídeos importados por nível, resumos e respostas |
| `ep_friends` · `ep_messages` | Amizades da Corrida e recados entre crianças (apagados depois de 7 dias) |

Sem `DATABASE_URL` o app continua funcionando, só sem histórico e sem painel de uso.

## Automação (GitHub Actions)

| Workflow | Quando | O que faz |
|---|---|---|
| `keep-awake.yml` | A cada 6 horas | Abre os apps num navegador e, se estiverem dormindo, acorda; também toca o banco Neon |
| `weekly-report.yml` | Segunda, 07:41 (Brasília) | Monta o resumo da semana de cada família e envia por Telegram e/ou e-mail |

## Módulos

| Arquivo | Responsabilidade |
|---|---|
| `app.py` | Fluxo e telas: Falar, Aprender, Histórico, Ajustes, Usuários, Pais |
| `config.py` | Modelos, vozes, ritmos e níveis |
| `prompts.py` | Cenários, situações e instruções da parceira |
| `syllabus.py` | Programa de gramática (CEFR para adultos, Cambridge Starters para crianças) |
| `services/llm.py` | Chamadas ao Claude |
| `services/voice.py` | Transcrição e síntese com reserva |
| `services/voice_chat.py` | Microfone mãos-livres no navegador |
| `services/live.py` | Modo ao vivo |
| `services/learn.py` | Tradutor, exercícios e perguntas de vídeo |
| `services/pronounce.py` | Teste de pronúncia palavra a palavra |
| `services/users.py` · `services/family.py` | Acesso, limites, chaves, conta da família e PIN |
| `services/galaxy.py` · `services/space.py` | Mapa e catálogo de galáxias e planetas |
| `services/rewards.py` · `album.py` · `goals.py` · `compete.py` | Estrelas e loja, álbum, metas com prêmio, Corrida e Desafio |
| `services/report.py` · `notify.py` | Resumo semanal e envio |
| `services/nav.py` · `i18n.py` | Menu (barra de baixo + lateral) e interface em inglês |
| `services/db.py` | Acesso ao banco e criação das tabelas |
