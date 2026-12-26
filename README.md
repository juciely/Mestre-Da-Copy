# Mestre da Copy — Kit editorial 2.0

Sistema original, genérico, compartilhável e editável, com 64 módulos estratégicos aprofundados, 15 perfis de escrita, um núcleo e quatro agentes. Sem dados de marcas específicas, chaves ou dependências externas.

## Claude Code
Descompacte o ZIP em uma pasta chamada mestre-da-copy-plugin. No terminal execute: claude --plugin-dir ./mestre-da-copy-plugin
Use o caminho real se estiver em outro local. Versões recentes aceitam o arquivo ZIP diretamente: claude --plugin-dir ./Mestre_da_Copy_Plugin_Claude_Code.zip
A flag carrega o plugin para a sessão atual. Para distribuição por catálogo, publique o código em um repositório e configure um marketplace conforme documentação; o pacote não publica nada.

## Comandos
Use /mestre-da-copy: seguido do nome: blog, reddit, copy, social, email, landing, ads, video, seo, campaign, sales, team-plan, review, brand-setup, learn. O núcleo é /mestre-da-copy:mestre-da-copy. O nome curto, como /blog, pode funcionar quando não há colisão.

Exemplos:
- /mestre-da-copy:brand-setup Cadastre esta marca a partir do briefing.
- /mestre-da-copy:team-plan Planeje uma campanha para este produto.
- /mestre-da-copy:blog Escreva um artigo completo com os fatos fornecidos.
- /mestre-da-copy:reddit Responda de modo útil ao post abaixo.
- /mestre-da-copy:learn Registre que não quero perguntas retóricas como transição.

## Estrutura
.claude-plugin/plugin.json — manifesto
skills/mestre-da-copy/SKILL.md — núcleo
skills/mestre-da-copy/profiles.md e routing.json — matriz de roteamento de 64/64 módulos
skills/mestre-da-copy/module-index.md — índice por critério de acionamento
skills/mestre-da-copy/references/ — 64 módulos (8 grupos de 8)
skills/mestre-da-copy/templates/ — 6 modelos de contexto
skills/<perfil>/SKILL.md — 15 atalhos
agents/ — 4 especialistas
tests/ — validação local, 20 fixtures comportamentais e 6 amostras lexicais

## Personalização
Execute brand-setup dentro de cada projeto. writing-context/ é o contexto privado da marca: não distribua dados de clientes. Execute learn para incorporar correções. Compartilhe o pacote original genérico. O responsável pela publicação pode escolher licença de redistribuição. O contexto é seletivo; não há garantia de número fixo de tokens.

## Referências
https://code.claude.com/docs/en/skills
https://code.claude.com/docs/en/plugins
https://support.claude.com/en/articles/12512180-use-skills-in-claude

## Validação
Execute python tests/validate.py após descompactar para validação estática e lexical. O pacote inclui 20 fixtures para teste comportamental nativo; elas não foram executadas no Claude Code. A arquitetura não tem dependência de serviços externos.

## Versão 2.0
Direção estratégica padrão: decisão antes de redação, evidência proporcional à promessa, CTA de estágio, diagnóstico de consciência e portão de rejeição. Os 64 módulos agora têm acionamento, procedimento, exemplo e critério de aceite. 100% dos módulos têm rota explícita. A escolha de licença para distribuição pública continua com o responsável.
