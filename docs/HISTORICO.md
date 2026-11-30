# Histórico do projeto

67 versões publicadas entre 24/11/2026 e 29/11/2026. Cada linha é um commit no `main`, que o Streamlit publica automaticamente.

## 24/11/2026

Do zero ao app no ar em um dia: conversa por voz mãos-livres, login Google, voz com reserva grátis→pago, níveis e assuntos de finanças, registro de uso no Neon, modo ao vivo com Gemini Live, painel de usuários, trilhas de gramática, vídeos e tradutor, temas imersivos Londres e Espaço, galáxias com planetas reais e missões infantis no formato Cambridge Starters, recompensas, álbum e Corrida Espacial.

<details><summary>42 commits</summary>

- `4bbe869` App de prática de conversação em inglês (v1)
- `778de00` Troca senha por login com Google (st.login) e lista de e-mails permitidos
- `8c749c6` Login: leitura segura de st.user
- `2cee67c` Voz com fallback: Groq/Edge grátis → Gemini → OpenAI (modelos mini) → gTTS
- `7aa0025` Conversa contínua mãos-livres + novo visual (branco, Tiffany, azul-bebê, amarelo)
- `d50cfe7` Visual: fonte não sobrescreve mais os ícones
- `bc861a9` Microfone contínuo grava em WAV 16 kHz (aceito por todos) + erro visível na tela
- `5a254f2` Níveis, assuntos (finanças etc.), encerrar por voz/botão, registro de uso e histórico (Neon)
- `ba4cf9b` Rodapé fixo: microfone compacto + Encerrar sempre visíveis
- `e226d59` DB: encontra DATABASE_URL mesmo dentro de uma seção dos Secrets
- `d7463a7` Voz devagar fixa, resposta mais rápida (0,9 s de silêncio) e despertador a cada 6 h
- `b39a4f2` Níveis Criança/Iniciante, correção 'Do you mean', modo ao vivo (Gemini Live grátis), painel de usuários, cara de app com logo
- `57e05e5` Ao vivo: mantém o estilo do componente + botão Voltar sem ligar
- `3abf48b` Aprender: trilha de gramática por nível, trilha de vídeos (Gemini lê 1x, Claude pergunta e corrige) e tradutor EN↔PT
- `ed92894` DB: cria tabelas novas automaticamente quando o código muda
- `4b564f0` DB: verificação de tabelas a cada uso
- `7a700c8` Exercícios: uma única resposta certa por questão + botão Refazer (admin)
- `71edd71` Importar playlist do YouTube por nível (AEF), tema espacial no modo infantil e ícone certo na tela de início
- `14d1398` Playlist: leitura mais resistente da página + aviso quando vier incompleta; nível AEF reconhece 'American English 1'
- `9b0d550` Modo infantil: barra de baixo continua visível na tela do astronauta
- `b46a863` Temas imersivos: Londres (adultos) e Espaço (nível Criança) com fotos, painel de vidro, parallax e zoom ao tocar
- `8af780b` Temas: fundos de galáxia e Londres para celular e computador, sol e foguete com foto
- `318c713` Temas: pílula escolhida em destaque e painel mais transparente
- `5a86cd5` Modo infantil: galáxias e planetas reais com nomes, mergulho no planeta e trilha de paradas; menu novo com ☰ em todas as telas; botões visíveis nos temas
- `c5939d7` Imagens reais do Sistema Solar e dos exoplanetas (de longe e de perto)
- `efd5f9e` Trilha: ícone de escrever visível no celular
- `fd32fb9` Vídeos: anterior/próximo, legendas em inglês, séries por nível (admin), novas playlists; textos de orientação removidos; resumo em PDF
- `b913aff` Menu: botão ☰ sem texto cortado no computador
- `655c978` Infantil: trilha no padrão Cambridge Young Learners (Starters) com revisão no chefão; conversa infantil com o robô Bip
- `48466e6` Nível único para o app inteiro (Falar, Aprender e Ajustes sincronizados) — o modo infantil não volta mais sozinho para o adulto
- `20b507a` Infantil: missões no formato Cambridge Starters — instrução em português (galáxia 1), áudio automático, opções com emoji, tradução escondida
- `0893534` Tela de login no tema Londres, com logo, recursos e botão do Google
- `a192660` Ícone no Mac: nosso manifesto (com logo) no lugar do manifesto do Streamlit
- `41112a9` Infantil: voz de criança/robozinho (Ana) e conversa por fases do Cambridge Starters, acompanhando a galáxia da trilha
- `a03c476` Fala entendida melhor: Whisper completo, dica de contexto da conversa, mais tempo de pausa e botão para desfazer o que foi entendido errado
- `d8aae92` Ao vivo: espera o aluno terminar (silêncio de 1,8 s; 2,4 s no infantil, detecção menos apressada) e parceira paciente com frases inacabadas
- `941c403` Infantil: missões sem espera, recompensas, loja e álbum, telas mais simples, vídeos em sequência e resumo da família
- `8fd3732` Botões com relevo e resposta ao toque; microfone em destaque com anel pulsando
- `5955c67` Infantil: nome 'Infantil', botões e abas com cores fortes, janelas escuras, loja em grade, tradutor para criança e sons de toque
- `e565278` Infantil: topo com cartões ilustrados (abas e galáxias), sem espaços vazios, responsivo; álbum de figurinhas com curiosidades em inglês e português
- `f7672d3` Infantil: Corrida Espacial (placar da semana) e Desafio Relâmpago; figurinhas ilustradas; Bip traduz e fala ao tocar; medalha e confete ao completar galáxia; festa ao comprar; avatar do astronauta; missões com historinhas variadas; limite diário ajustável
- `9a7f93e` Infantil: Desafio com voz instantânea, corrida justa por meta pessoal, 'Como se diz?' infantil, metas de figurinhas menores; pais: autorização com aviso de dados, regras de segurança do Bip, limite de tempo diário, relatório do que aprendeu, apagar conversas, fim de vídeo sem sugestões do YouTube

</details>

## 25/11/2026

Conta da família com Perfil Criança e Perfil Pais (PIN), resumo semanal por Telegram e e-mail, tema Londres em cartões ilustrados, interface adulta em inglês, música ambiente, exercícios com correção de bom senso e o cartão Revisar frase com teste de pronúncia.

<details><summary>7 commits</summary>

- `e618df8` Conta da família criada pelo pai, com Perfil Criança e Perfil Pais (PIN); resumo semanal por Telegram e/ou e-mail (automático às segundas + botão); amigos na Corrida Espacial; música de fundo e liga/desliga de sons; Falar infantil em cartões; microfone redondo
- `a81c105` Tema Londres no mesmo padrão do infantil: cartões ilustrados no Aprender (Gramática, Vídeos, Tradutor, Corrida) e no Falar (nível, modo, situação); Corrida e Desafio para adultos
- `8646cad` Tema Londres: ilustrações dos cartões do Aprender e das 23 situações do Falar
- `4632b53` Perfil adulto em inglês (menus, botões, avisos; infantil e área dos pais seguem em português; opção de idioma em Ajustes); música mais alta com volume no botão 🔊, abaixa sozinha quando o app fala ou um vídeo toca e desliga na conversa por voz; trilha própria de Londres
- `aa6e1bf` Ajustes: corrige nome de variável repetido entre sons e limite de planetas
- `bcfb527` Exercícios: correção com bom senso (aceita a resposta dentro da frase, maiúsculas, pontuação, aspas), orientação clara em toda pergunta de escrever (inclusive nas antigas), 'você escreveu' na correção; geração nova com uma lacuna só e instrução explícita (adulto e infantil)
- `dbfd53e` Revisar frase (entendimento, gramática, literal, mais natural) com áudio normal/devagar, palavras para tocar e teste de pronúncia generoso ('eu falei certo', melhor de 3); pronúncia também no 'Como se diz?' do infantil; orientação padrão nas perguntas de escolher

</details>

## 28/11/2026

Ajustes de usabilidade no infantil: figura grande nas perguntas de olhar e botões de ouvir que falam no próprio toque, inclusive no Android.

<details><summary>2 commits</summary>

- `54a8d48` Infantil: figura grande nas perguntas de olhar (campo 'picture'); geração exige figura em 'olhe', sim/não e frases que dependem de imagem e descarta as que vierem sem; figura também no Desafio
- `75e3c8c` Botões de ouvir falam no próprio toque (tradutor infantil e desafio), áudio do servidor com voz do aparelho de reserva; contorna bug do Android com cancel+speak; coluna falas/dia como texto

</details>

## 29/11/2026

Metas da semana com prêmio, Corrida com parceiro adulto que ultrapassa por pouco, limite diário por galáxias, recados em inglês com frases prontas no estilo de um app de mensagens, meta diária de desenhos, resumo da conversa em streaming, painel de usuários simplificado e versão adaptada para computador.

<details><summary>16 commits</summary>

- `bdf6cbe` Meta da semana no Infantil com prêmio (configurável pelo admin e pelos pais, festa + aviso ao bater, histórico com 'entregue'); parceiro de corrida: adulto corre com o perfil infantil sempre um pouco atrás da criança
- `8abd88d` Corrida: barras cheias proporcionais ao líder, com a linha de chegada de cada um marcada
- `32dd2c2` Infantil: limite diário respeitado também no 'próximo planeta' (novas opções por galáxia, padrão 3 galáxias); progresso da criança no admin; parceiro passa na frente uma vez por dia (corrida e desafio) até a criança passar de novo
- `5ba2f25` Corrida: ultrapassagem nunca abre distância grande
- `c9c477b` Corrida: botão 'Passar' para o adulto parceiro (na aba Corrida e em Usuários); sem toque no dia, a ultrapassagem automática acontece uma vez
- `2077afd` Recados em inglês entre crianças amigas (frases prontas, ouvir pronúncia, somem em 7 dias; nunca com adultos); convites de amizade só dentro do mesmo grupo (criança/adulto)
- `20864f8` Recados: o parceiro de corrida ligado pelo admin troca recados (frases prontas em inglês) com a criança; aviso de recado novo para o parceiro
- `f40c377` Recados viram tela própria (💌 na barra do Infantil; no adulto fica no ☰ com aviso): conversa compacta com rolagem, frases prontas em chips que deslizam, tocar no recado fala em inglês, foguetinho com o número de recados novos
- `982288b` Recados: cabeçalho com o astronauta e o nome de quem está na conversa
- `6b4dc3b` Recados estilo WhatsApp: lista de conversas (último recado, hora, foguetinho de novos) e conversa aberta com ← para voltar; com um contato só, abre direto
- `615eb59` Recados: sempre abre na lista e a conversa sempre tem ← para fechar
- `768d57c` Infantil: meta diária de desenhos em inglês (1-3 por dia, acumula o que faltar), 🎬 no topo da galáxia, aviso com botão 'Assistir agora'; configurável no admin e na área dos pais
- `e3cf73f` Falar: ao encerrar, aviso grande 'Gerando seu resumo…' no meio da tela e o resumo aparece enquanto é escrito (streaming)
- `831510b` Usuários simplificado: lista de pessoas em cartões (crianças, famílias, adultos), cadastro curto, página da criança em blocos (Como está indo, Metas e prêmio, Limites, Corrida e recados, Conversas, Conta) e opções técnicas em 'avançadas'; área dos pais usa os mesmos blocos; limites por criança
- `f572850` Metas da criança à vista e salvando na hora: planetas por semana, desenhos por dia, falas com o Bip por dia (nova, com 🗣️ no topo da galáxia e botão 'Conversar agora') e prêmio
- `c65c9f3` Versão adaptativa para computador: conteúdo usa a tela larga, tiles em mais colunas, galáxia maior; recados com frases em várias linhas, clique, arrastar e roda do mouse

</details>
