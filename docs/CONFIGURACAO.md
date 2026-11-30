# Configuração e publicação

## 1. Publicar no Streamlit Cloud
1. Faça um fork ou clone deste repositório.
2. Em **share.streamlit.io** → *Create app* → escolha o repositório, branch `main`, arquivo `app.py`.
3. Em *Advanced settings → Secrets*, cole o conteúdo de [`.streamlit/secrets.toml.example`](../.streamlit/secrets.toml.example) com suas chaves reais.
4. *Deploy*. No celular, abra o link e permita o microfone.

> Nunca suba um `.streamlit/secrets.toml` para o GitHub — ele já está no `.gitignore`.

## 2. Chaves (Secrets do Streamlit)

| Chave | Para quê | Obrigatória? |
|---|---|---|
| `ANTHROPIC_API_KEY` | Conversa, correções, resumo e exercícios | Sim |
| `GROQ_API_KEY` | Ouvir a fala (1ª opção, grátis) | Não |
| `GEMINI_API_KEY` | Ouvir e falar (2ª opção), modo ao vivo e leitura de vídeos | Não |
| `OPENAI_API_KEY` | Reserva paga final de voz | Não |
| `DATABASE_URL` | Histórico, progresso e painel de uso (Neon, plano grátis) | Recomendado |
| `ALLOWED_EMAILS` | E-mails administradores; outras pessoas entram se liberadas em 👥 Usuários | Recomendado |
| `[auth]` | Login com Google (ver abaixo) | Recomendado |
| `ENCRYPTION_KEY` | Criptografar chaves próprias dos usuários (se ausente, usa o `cookie_secret`) | Opcional |
| `TELEGRAM_BOT_TOKEN` | Resumo da família pelo Telegram | Opcional |
| `SMTP_USER` · `SMTP_PASSWORD` (`SMTP_HOST`, `SMTP_PORT`) | Resumo da família por e-mail (ex.: Gmail com senha de app) | Opcional |

Sem nenhuma chave de voz, a fala do app ainda funciona pelo Edge TTS (grátis, sem chave). Configure um limite de gasto mensal em cada painel pago.

## 3. Login com Google
1. Google Cloud Console → *APIs & Services → Credentials → Create credentials → OAuth client ID* → tipo **Web application**.
2. Em *Authorized redirect URIs*: `https://SEU-APP.streamlit.app/oauth2callback`.
3. Copie *Client ID* e *Client secret* para a seção `[auth]` dos Secrets, com um `cookie_secret` longo e aleatório.
4. A tela de consentimento pode ficar em modo de teste: adicione como *test users* os e-mails de quem vai usar.

## 4. Resumo semanal das famílias
- **Telegram:** crie um bot no @BotFather e coloque o token em `TELEGRAM_BOT_TOKEN`. Na área dos Pais, o app mostra o link para conectar a conversa ou um grupo.
- **E-mail:** no Gmail, gere uma *senha de app* e use em `SMTP_PASSWORD`.
- **Envio automático:** no GitHub, em *Settings → Secrets and variables → Actions*, cadastre `DATABASE_URL`, `TELEGRAM_BOT_TOKEN`, `SMTP_USER` e `SMTP_PASSWORD`. O workflow `weekly-report.yml` roda toda segunda às 07:41 (Brasília); para mandar na hora, *Actions → Resumo semanal para as famílias → Run workflow*.

## 5. Manter o app acordado
`keep-awake.yml` roda a cada 6 horas e acorda os apps listados em `APP_URLS`. Com o secret `DATABASE_URL` no GitHub, ele também acorda o banco Neon. Para rodar na hora: *Actions → Manter apps acordados → Run workflow*.

## 6. Ajustes rápidos (`config.py`)
- Mais qualidade na conversa: `CHAT_MODEL = "claude-sonnet-5-5"`.
- Outra voz grátis: `EDGE_VOICE` (ex.: `en-US-AndrewNeural`, `en-GB-SoniaNeural`).
- Ritmo da voz por nível: `EDGE_RATES` e o campo `pace` em `LEVELS`.
- Nova situação de conversa: adicione uma linha em `SCENARIOS` no `prompts.py`.

## Dica
Depois de um deploy, o Streamlit às vezes mantém módulos antigos na memória. Se algo novo não aparecer, use *Manage app → Reboot*.
