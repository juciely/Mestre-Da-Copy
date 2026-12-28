# Mestre da Copy 2.0: skills de copywriting para Claude Code

> **Mestre da Copy é um plugin gratuito e de código aberto (MIT) com 16 skills de copywriting e marketing de conteúdo em português brasileiro para Claude Code.** Planeje, escreva, revise e adapte anúncios, posts, carrosséis, roteiros de Reels, e-mails, landing pages e artigos SEO com voz de marca, evidências e critérios de qualidade.

**English:** Mestre da Copy is an open-source (MIT) Claude Code plugin with 16 copywriting and content marketing skills written in Brazilian Portuguese: ads, social posts, short video scripts, email, landing pages, SEO and editorial review.

**64 módulos de conhecimento · 15 perfis · 16 skills contando o núcleo · 4 agentes · 20 casos de teste comportamental**

## Índice

- [Skills de copywriting incluídas](#skills-de-copywriting-incluídas)
- [O que é e por que usar](#o-que-é-e-por-que-usar)
- [Instalação passo a passo](#instalação-passo-a-passo)
- [Primeiros 10 minutos](#primeiros-10-minutos)
- [Guia de comandos](#guia-de-comandos)
- [Reels e vídeos curtos](#reels-e-vídeos-curtos)
- [Carrosséis para Instagram](#carrosséis-para-instagram)
- [Campanha e reaproveitamento de conteúdo](#campanha-e-reaproveitamento-de-conteúdo)
- [Antes e depois](#antes-e-depois)
- [Personalização e aprendizado](#personalização-e-aprendizado)
- [Como funciona](#como-funciona)
- [Autoria](#autoria)
- [Validação, limites e roadmap](#validação-limites-e-roadmap)

## Skills de copywriting incluídas

| Skill | Para que serve |
|---|---|
| `copy` | Copy comercial, ofertas e posicionamento |
| `ads` | Anúncios para Meta Ads e Google Ads |
| `landing` | Landing pages e páginas de vendas |
| `email` | E-mail marketing |
| `sales` | Mensagens comerciais, prospecção e objeções |
| `social` | Posts, carrosséis e Stories |
| `video` | Roteiros de Reels, Shorts e TikTok |
| `blog` | Artigos de blog e guias |
| `seo` | Pesquisa de palavras-chave e auditoria SEO |
| `reddit` | Respostas em Reddit e comunidades |
| `campaign` | Campanhas e calendário editorial |
| `team-plan` | Planejamento editorial com agentes |
| `brand-setup` | Cadastro de voz, público e oferta da marca |
| `review` | Revisão editorial antes de publicar |
| `learn` | Registro de regras a partir de feedback |
| `mestre-da-copy` | Núcleo: tarefas híbridas e seleção de perfil |

## O que é e por que usar

O Mestre da Copy organiza conhecimento de escrita, estratégia, copywriting, psicologia de marketing responsável e SEO em arquivos Markdown. Em vez de pedir apenas “escreva um post”, você fornece um objetivo e o sistema consulta os módulos adequados, considera a voz da marca e aplica um checklist editorial antes de devolver a peça.

Use quando você produz conteúdo regularmente, gerencia marcas, precisa de consistência entre formatos ou quer aproveitar feedback sem reexplicar tudo a cada sessão. É útil para redatores, freelancers, criadores, equipes de marketing, empreendedores e agências. O kit é genérico: não exige vender high ticket, atuar em um nicho específico ou usar uma plataforma de redes sociais.

O que esperar: briefing mais claro, seleção de framework coerente, copy pronta para edição/publicação, argumentos mais específicos, CTAs proporcionais, menos clichês e marcação de fatos que precisam de confirmação. O sistema não é garantia de conversão, viralização, ranking ou receita; também não substitui revisão humana.

## Instalação passo a passo

### Opção A — Claude Code (recomendada para comandos e agentes)

**Instalação em um passo** (Claude Code 2.1.275 ou mais recente), digitando dentro do Claude Code:

```text
/plugin install mestre-da-copy --marketplace juciely/Mestre-Da-Copy
```

Em versões anteriores:

```text
/plugin marketplace add juciely/Mestre-Da-Copy
/plugin install mestre-da-copy@mestre-da-copy
```

**Instalação manual:**

1. Instale o Claude Code conforme a [documentação oficial](https://code.claude.com/docs/en/overview) e confirme que o comando `claude` funciona no terminal.
2. No GitHub, clique em **Code → Download ZIP** ou clone a pasta:

```bash
git clone https://github.com/juciely/Mestre-Da-Copy.git
cd Mestre-Da-Copy
```

3. Se baixou o ZIP, descompacte-o e abra um terminal dentro da pasta que contém `.claude-plugin`, `skills` e `agents`. Não execute de dentro da pasta `skills`.
4. Carregue o plugin nesta sessão:

```bash
claude --plugin-dir .
```

5. No campo de mensagem do Claude Code, digite `/mestre-da-copy:brand-setup` e faça o primeiro cadastro. Para confirmar que os comandos foram reconhecidos, digite `/mestre-da-copy:` e procure os perfis.

**Onde usar se os arquivos da sua marca estão em outro projeto?** Abra o terminal na pasta do projeto da marca e carregue o plugin usando o caminho absoluto da pasta `Mestre-Da-Copy`:

```bash
claude --plugin-dir /caminho/para/Mestre-Da-Copy
```

No Windows, por exemplo, use `claude --plugin-dir "C:\Projetos\Mestre-Da-Copy"` substituindo pelo caminho real. Os exemplos acima carregam o plugin para a sessão atual. Para instalação persistente, use os comandos de marketplace no início desta seção.

### Opção B — Skill no Claude web

Se quiser apenas a skill de escrita, sem os atalhos individuais do plugin, compacte a pasta `skills/mestre-da-copy` mantendo o `SKILL.md`, `profiles.md`, `routing.json`, `module-index.md`, `references/` e `templates/` juntos. No Claude, use a área de Plugins/Habilidades e faça upload do ZIP da skill conforme a [documentação oficial](https://support.claude.com/en/articles/12512180-use-skills-in-claude). Ative a execução de código/criação de arquivos se a interface solicitar.

Peça então: “Use a skill Mestre da Copy com perfil social para criar um carrossel sobre [tema]”. Os nomes de comando com barra e os agentes de Claude Code dependem desse ambiente; não presuma que estarão disponíveis no chat web. Mantenha os arquivos de marca no projeto ou envie-os quando necessário.

## Primeiros 10 minutos

Faça os quatro passos abaixo uma vez para cada marca. Os comandos são digitados dentro do Claude Code, não no terminal do sistema.

**1. Cadastre a marca**

```text
/mestre-da-copy:brand-setup
Minha marca vende consultoria de organização empresarial.
Meu público: donos de pequenas empresas.
Voz: direta, estratégica, acolhedora, sem jargão.
Proibições: clichês, perguntas retóricas como transição e promessas sem prova.
Oferta: consultoria sob proposta; preço e condições ainda não confirmados.
Crie o contexto local sem inventar informações.
```

O que esperar: arquivos Markdown em `writing-context/` no projeto autorizado, com dados conhecidos e lacunas identificadas. Essa pasta é particular da marca; não a publique no repositório genérico.

**2. Planeje o conteúdo antes de escrever**

```text
/mestre-da-copy:team-plan
Planeje 3 conteúdos para Instagram nesta semana.
Objetivo: apresentar o serviço e gerar pedidos de proposta.
Identifique público, estágio de consciência, ângulo, formato, CTA e evidência necessária.
Não escreva as peças finais ainda.
```

Você recebe um plano editorial, não precisa inventar assuntos a cada dia. Se quiser executar o plano imediatamente, diga isso.

**3. Produza uma das peças**

```text
/mestre-da-copy:social
Execute o primeiro conteúdo do plano em carrossel de 6 slides.
Entregue a copy slide por slide, legenda complementar e um CTA.
Não invente casos de clientes ou resultados.
```

**4. Revise e aprenda**

```text
/mestre-da-copy:review
Revise a copy anterior com as regras da marca. Elimine abstrações e promessas não sustentadas.
```

Se identificar um padrão ruim e quiser que a correção fique registrada para próximas sessões:

```text
/mestre-da-copy:learn
Registre na voz desta marca: evitar começar três parágrafos consecutivos com a mesma construção.
Alternativa: variar as aberturas conforme a informação.
```

## Guia de comandos

Use o prefixo completo `/mestre-da-copy:` para evitar colisões com outros plugins. O nome curto pode funcionar se não houver colisão. Todos os perfis abaixo existem na versão 2.0.

| Comando | Quando / onde usar | Por quê / o que esperar | Exemplo de pedido |
|---|---|---|---|
| `/mestre-da-copy:brand-setup` | Início de uma marca ou novo projeto | Contexto local de voz, oferta e público | “Cadastre a marca a partir do briefing.” |
| `/mestre-da-copy:team-plan` | Antes de artigo longo, campanha, página complexa | Plano com estrutura, etapas, evidências e aceitação | “Planeje 3 peças para lançamento.” |
| `/mestre-da-copy:copy` | Copy comercial, oferta, posicionamento | Framework adequado, benefício, mecanismo e CTA | “Escreva texto de oferta, sem preço.” |
| `/mestre-da-copy:social` | Instagram, LinkedIn, threads, carrossel, legenda e Stories | Copy por formato, ideia central, gancho, sequência e CTA | “Carrossel de 7 slides sobre organização.” |
| `/mestre-da-copy:video` | Reels, Shorts, TikTok, reels Face to Camera ou podcast | Roteiro falado, ritmo, duração estimada e encerramento | “15s, só a fala, sem legendas.” |
| `/mestre-da-copy:blog` | Site, blog, artigo de opinião ou guia | Texto organizado por intenção, fontes e subtítulos | “Guia de calendário editorial.” |
| `/mestre-da-copy:seo` | Pesquisa de pauta, estrutura e auditoria SEO | Mapa de palavras-chave, intenção, recomendações | “Audite este artigo e proponha melhorias.” |
| `/mestre-da-copy:reddit` | Respostas em Reddit e comunidades | Texto útil, conversacional e sem promoção disfarçada | “Responda este post com sugestões.” |
| `/mestre-da-copy:email` | Relacionamento, oferta ou follow-up por e-mail | Assunto, corpo, argumentação e próximo passo | “Apresente a proposta sem falsa urgência.” |
| `/mestre-da-copy:landing` | Landing page, página de vendas | Seções de proposta, mecanismo, benefícios, prova e CTA | “Escreva landing para o serviço confirmado.” |
| `/mestre-da-copy:ads` | Facebook Ads, Google Ads e outros criativos | Variações de copy com hipóteses de teste | “Crie 3 ângulos para testar.” |
| `/mestre-da-copy:sales` | Mensagens comerciais, prospecção e negociação | Comunicação proporcional à relação e objeção | “Responda um lead interessado no escopo.” |
| `/mestre-da-copy:campaign` | Calendário, campanha e sequência multicanal | Pautas, etapas, distribuição e indicadores | “Monte duas semanas, 3 posts por semana.” |
| `/mestre-da-copy:review` | Revisão antes de aprovar ou publicar | Texto revisado, claims e bloqueantes corrigidos | “Remova clichês e valide o briefing.” |
| `/mestre-da-copy:learn` | Feedback editorial que deve persistir | Nova regra local, com escopo e alternativa | “Registre a proibição de falsa urgência.” |
| `/mestre-da-copy:mestre-da-copy` | Tarefa híbrida ou perfil ainda indefinido | Seleção inteligente dos módulos pertinentes | “Adapte o artigo para e-mail e vídeo.” |

## Reels e vídeos curtos

Use `/mestre-da-copy:video` para criar roteiros. Você pode pedir duração aproximada de 15, 30, 60 ou 90 segundos, formato Face to Camera, Lo-Fi, podcast, apresentação ou narração. Informe a plataforma, a audiência, o objetivo, a fala obrigatória (se houver), o idioma e se quer indicações de cenas, legendas ou apenas áudio falado.

### Exemplo: Reel educativo de aproximadamente 15 segundos

```text
/mestre-da-copy:video
Crie um Reel de 15 segundos para uma consultora de marketing digital.
Público: mulheres que vendem serviços profissionais.
Tema: vender antes de refazer toda a identidade visual.
Estilo face to camera, direto, estratégico e acolhedor.
Sem legendas, legendas visuais, descrição de roupa ou música. Entregue apenas a fala.
```

**Exemplo de saída:**

> Antes de refazer sua identidade visual, apresente sua oferta a uma pessoa real. As dúvidas dela podem mostrar o que precisa mudar na sua comunicação. Comece pela oferta.

Você pode usar a fala como roteiro de gravação, texto para teleprompter ou prompt em ferramentas de vídeo. O plugin escreve o conteúdo; não gera automaticamente vídeo, voz ou avatar. A duração depende do ritmo real da narração, portanto confirme lendo ou gravando.

### Exemplo: série de Reels

```text
/mestre-da-copy:campaign
Planeje 5 Reels de 30 segundos sobre marketing de serviços.
Quero uma sequência: descoberta, diagnóstico, processo, objeções e oferta.
Para cada vídeo, apresente gancho, objetivo, ideia central e CTA.
Depois use o perfil video para escrever cada roteiro.
```

## Carrosséis para Instagram

Use `/mestre-da-copy:social` quando quiser uma sequência em slides. Informe número de telas, objetivo, tema, formato, proporção, limite de texto e tom. O plugin pode descrever direção visual se solicitada, mas não cria automaticamente um arquivo no Canva.

### Exemplo: carrossel de 6 slides

```text
/mestre-da-copy:social
Crie um carrossel de 6 slides, formato 4:5, para uma marca de consultoria.
Tema: planejamento editorial sem excesso de tarefas.
Quero capa forte, conteúdo aplicável, um CTA e legenda complementar.
Escreva estratégico, sem promessas de resultado.
```

| Slide | Copy ilustrativa | Papel editorial |
|---|---|---|
| 1 | Seu calendário precisa funcionar na sua rotina. | Gancho |
| 2 | Comece pela capacidade real da equipe, não pela quantidade de posts dos concorrentes. | Problema |
| 3 | Escolha três temas ligados às necessidades do público. | Decisão |
| 4 | Registre objetivo, formato, data e responsável. | Método |
| 5 | Reserve um horário para preparar as peças e outro para revisar o que foi publicado. | Execução |
| 6 | Escolha a próxima pauta e coloque uma data no calendário. | CTA |

**Legenda complementar ilustrativa:** Um calendário editorial serve para organizar decisões. Comece com a frequência que você consegue sustentar e mantenha espaço para ajustar as pautas com base nas dúvidas dos clientes. Ao revisar a semana, observe quais conteúdos ajudam o público a avançar para o próximo passo.

### Stories, conteúdo de autoridade e high ticket

Use o perfil social para sequências de Stories: peça uma ideia por tela, indicação de interação se pertinente, oferta e CTA. Para conteúdo high ticket, combine social, copy, sales e landing, conformando o argumento a público, escopo, mecanismo, evidência e critérios de qualificação.

```text
/mestre-da-copy:social
Crie 5 Stories para apresentar meu serviço de consultoria.
Primeiro contextualize a necessidade, depois explique meu processo e convide para solicitar uma proposta.
Não invente preço, depoimentos, vagas ou urgência.
```

## Campanha e reaproveitamento de conteúdo

Você não precisa criar conteúdo novo para cada rede. Inicie com um artigo ou roteiro principal, use o perfil `campaign` para planejar adaptações e selecione `social`, `video`, `email` ou `reddit` conforme o canal. Peça que cada adaptação preserve a tese, mude o formato e adote CTA adequado. Reddit deve responder à conversa; não publique anúncio disfarçado em comunidades.

```text
/mestre-da-copy:campaign
Transforme este artigo em 1 Reel de 30 segundos, 1 carrossel de 6 slides, 3 Stories e 1 e-mail.
Preserve a tese e os fatos. Adapte tom, gancho e CTA por canal.
Apresente o calendário e depois as peças completas.
```

## Antes e depois

Os exemplos abaixo são demonstrações editoriais ilustrativas. A coluna “pedido genérico” mostra padrões possíveis de texto sem contexto; não representa teste controlado ou comparação de desempenho entre modelos.

| Situação | Exemplo de escrita genérica | Exemplo de escrita orientada pelo sistema | O que mudou |
|---|---|---|---|
| Reel de marketing | “Desbloqueie seu potencial e transforme seu negócio!” | “Antes de refazer sua identidade visual, apresente sua oferta a uma pessoa real.” | Verbo concreto e ação aplicável. |
| Carrossel | “5 dicas incríveis para o sucesso.” | “Como organizar uma semana de conteúdo sem criar tarefas que sua equipe não consegue manter.” | Gancho específico, público e problema. |
| Oferta high ticket | “Meu método revolucionário garante resultados!” | “A consultoria é voltada a quem precisa organizar processos e definir prioridades. Solicite uma proposta para avaliar o escopo.” | Oferta clara, sem garantia inventada. |
| SEO | “Tudo que você precisa saber sobre marketing digital.” | “Como montar um calendário editorial: campos, exemplo e rotina de revisão.” | Intenção informacional explícita. |
| Reddit | “Conheça meu método e descubra como mudar sua vida.” | “Tenta separar o rascunho da revisão. Anota os pontos primeiro e deixa a edição para depois.” | Resposta útil sem promoção disfarçada. |

## Personalização e aprendizado

O projeto da marca pode ter um diretório `writing-context/` com:

```text
writing-context/
├── voice.md          # tom, vocabulário, ritmo, exemplos
├── anti-patterns.md  # erros a evitar e alternativas
├── product.md        # fatos, condições, limites e provas
├── audience.md       # público, necessidades e posicionamento
├── sources.md        # fontes e links reais
└── examples.md       # exemplos autorizados e aprovados
```

Esses arquivos são lidos sob demanda e permitem consistência sem colar um prompt longo a cada sessão. Para múltiplas marcas, mantenha projetos ou pastas de contexto separados. Use `learn` para registrar regras após feedback explícito. O sistema deve preservar regras existentes, distinguir preferência contextual de regra permanente e nunca editar o pacote compartilhado para armazenar dados privados de clientes.

Exemplo de regra de aprendizado:

```markdown
- Padrão rejeitado: “não é só X, é Y”
- Motivo: contraste vago e previsível
- Alternativa: declarar o benefício e explicar o mecanismo
- Escopo: toda comunicação comercial da marca
```

## Como funciona

### Orquestração

```mermaid
flowchart TD
  A[Briefing e arquivos de marca] --> B[Seleção do perfil e módulos]
  B --> C[Estrategista: intenção, público e plano]
  C --> D[Pesquisador: fatos e lacunas]
  D --> E[Redator: copy e estrutura]
  E --> F[Revisor: fatos, voz e portão de rejeição]
  F --> G[Texto final e pendências separadas]
```

Em tarefas simples, o fluxo é leve e pode ocorrer sem agentes separados. Em trabalhos complexos e em ambientes com ferramentas de agentes disponíveis, o núcleo orienta delegação aos quatro especialistas. A execução efetiva depende das capacidades do Claude Code.

### Arquitetura do repositório

```text
.claude-plugin/
  plugin.json               # manifesto do plugin
agents/                     # estrategista, pesquisador, redator, revisor
skills/
  mestre-da-copy/
    SKILL.md                 # núcleo e fluxo obrigatório
    profiles.md              # matriz de acionamento
    routing.json             # roteamento validável
    module-index.md          # índice dos 64 módulos
    references/              # 8 grupos de 8 módulos
    templates/               # 6 modelos de contexto
  blog/ reddit/ copy/ social/ ...  # 15 perfis
tests/                      # validação, 20 casos de teste e amostras lexicais
```

| Grupo de módulos | O que fornece |
|---|---|
| Voz | Tom, ritmo, linguagem natural, inclusão e padrões proibidos |
| Copywriting | AIDA, PAS, PASP, antes/depois/ponte, ganchos, benefícios e CTA |
| Psicologia | Consciência, motivação, autoridade, prova, atrito e escassez responsável |
| Estratégia | Briefing, público, posicionamento, funil, pautas, campanhas e testes |
| SEO | Intenção, keywords, estrutura, on-page, links e auditoria |
| Formatos | Blog, Reddit, social, e-mail, landing, anúncios, vídeo e vendas |
| Pesquisa | Produto, fontes, claims, concorrência, entrevistas e contexto de marca |
| Qualidade | Plano, revisão, rubrica, checagem, rejeição, aprendizagem e testes |

## Autoria

Criado por Juciely Soares de Souza (Maju), da [Maju Mídia](https://majumarketing.com.br).

## Validação, limites e roadmap

Após clonar ou descompactar, execute:

```bash
python tests/validate.py
```

A versão 2.0 passou por 129 verificações estáticas/lexicais e três simulações editoriais independentes. Os 64 módulos têm roteamento explícito. Os 20 casos de teste em `tests/editorial-fixtures.json` estão disponíveis para executar no Claude Code; não foram todos executados nativamente. Os testes lexicais não garantem qualidade comercial ou resultados de SEO.

**Perguntas frequentes**

- **Existem skills de copywriting em português para Claude Code?** Sim. O Mestre da Copy reúne 16, escritas em português brasileiro e distribuídas sob licença MIT.
- **É gratuito?** O plugin é gratuito. O uso do Claude Code depende do seu plano ou da sua conta na Anthropic.

- **Preciso carregar todos os módulos?** Não. O núcleo seleciona primários e condicionais conforme o perfil.
- **Posso usar várias marcas?** Sim, mantendo contextos separados.
- **Pode escrever para qualquer nicho?** Sim, desde que briefing, evidências, restrições e políticas aplicáveis sejam respeitados.
- **Gera imagens e vídeos?** Não automaticamente. Entrega roteiro, copy e direção criativa quando solicitada.
- **Publica em redes sociais?** Não automaticamente; a publicação exige ferramenta e autorização apropriadas.
- **Promete viralização ou vendas?** Não. O objetivo é qualidade editorial e adequação estratégica.
- **O que fazer se o comando não aparece?** Confirme que Claude Code está instalado, que a pasta do plugin contém `.claude-plugin/plugin.json` e que a sessão foi aberta com `--plugin-dir` apontando para ela. Digite o nome completo do comando.

### Roadmap — possíveis comandos especializados (ainda não implementados)

A versão 2.0 já atende os casos abaixo pelos perfis existentes; a próxima expansão pode criar atalhos próprios. Não tente chamar os nomes planejados como se já estivessem instalados.

| Comando planejado | Finalidade | Como obter hoje na 2.0 |
|---|---|---|
| `/reels` | Roteiros de 15, 30, 60 e 90 segundos, retenção e CTA | `/mestre-da-copy:video` |
| `/carrossel` | Capa, slide por slide, direção visual e legenda | `/mestre-da-copy:social` |
| `/stories` | Sequências de autoridade, relacionamento e vendas | `/mestre-da-copy:social` |
| `/viral` | Hipóteses de compartilhamento e retenção, sem garantias | `/mestre-da-copy:social` + `campaign` |
| `/high-ticket` | Posicionamento premium, qualificação e ofertas | `/mestre-da-copy:copy` + `sales` + `landing` |
| `/repurpose` | Adaptação de um conteúdo em vários formatos | `/mestre-da-copy:campaign` + perfis de formato |

### Compartilhamento

O kit não contém chaves, dados de clientes nem dependências externas. O projeto é distribuído sob a [licença MIT](LICENSE). O repositório é público; nunca envie seu contexto privado de marca, depoimentos sem autorização ou dados de clientes junto a ele.

### Referências oficiais

- [Skills no Claude Code](https://code.claude.com/docs/en/skills)
- [Plugins no Claude Code](https://code.claude.com/docs/en/plugins)
- [Como usar skills no Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
