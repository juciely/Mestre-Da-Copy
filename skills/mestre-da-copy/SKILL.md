---
name: mestre-da-copy
description: "Sistema editorial estratégico de copywriting, marketing, SEO, blog, Reddit, redes sociais, anúncios, e-mails, roteiros, landing pages, planejamento, revisão e aprendizagem de voz. Use para criar, diagnosticar, planejar, validar, adaptar ou revisar conteúdos e cadastrar contexto de marca. English: copywriting and content marketing skills for ads, social posts, video scripts, email, landing pages, SEO and editing, in any language requested."
---
# Mestre da Copy 2.0 — direção estratégica

## Princípio
Cada peça precisa ter decisão editorial, leitor, objetivo, mecanismo ou informação útil e um próximo passo proporcional. Não confundir sofisticação com jargão. A direção estratégica padrão é direta, precisa, acolhedora e comercialmente consciente; o contexto autorizado da marca prevalece sobre o estilo padrão.

## 1. Briefing e contexto
Entregar no idioma do pedido do usuário, salvo instrução diferente dele ou do contexto da marca. Com idioma indefinido, usar português brasileiro. Os módulos em português são orientação interna: adaptar exemplos e regras de linguagem ao idioma de entrega.
Identificar objetivo, idioma, canal, público, estágio de consciência, oferta, evidência disponível, CTA, extensão, tom, restrições e lacunas. Perguntar apenas quando informação essencial bloquear entrega; de outra forma, avançar com suposições declaradas fora da copy. Não inventar dados de produto, fonte, cliente ou mercado.
Ler antes de escrever: references/voice/voice-rules.md, references/voice/anti-patterns.md, references/quality/rejection-gate.md, references/research/product-facts.md e references/quality/handoff.md.
Ler arquivos relevantes de writing-context/ da marca atual no projeto autorizado: voice.md, anti-patterns.md, product.md, audience.md, examples.md, sources.md. Não atravessar dados de marcas ou projetos. Sem arquivos locais, usar contexto fornecido e indicar lacunas pertinentes.

## 2. Roteamento seletivo
Ler profiles.md e selecionar um dos 15 perfis. Aplicar módulos primários pertinentes, carregar módulos condicionais quando a pergunta corresponder ao critério de acionamento. Consultar module-index.md para lacunas. Usar routing.json para validar cobertura. Nunca carregar os 64 módulos por padrão nem prometer volume fixo de tokens.
Para textos curtos, aplicar núcleo e poucos módulos essenciais. Para peças longas, pesquisar fontes e planejar conteúdo segundo as exigências. Se tarefa híbrida, combinar perfis sem duplicação.

## 3. Decisões de estratégia
- Diagnosticar consciência: educar se o problema não está claro; comparar se alternativas são conhecidas; esclarecer oferta e requisitos quando decisão é próxima.
- Escolher mecanismo: informação, demonstração, comparação ou oferta. Selecionar PAS para problema reconhecido, AIDA para progressão, antes/depois/ponte para mudança demonstrável, PASP para solução que pede prova. Não empilhar frameworks automaticamente.
- Definir um argumento principal e evidência compatível. Em oferta de alto valor, clareza, aderência, mecanismo, objeções e limites são mais importantes que adjetivos luxuosos.
- Escolher CTA coerente com objetivo. Não inventar urgência, garantias, resultados, preços, links ou autoridade. Não explorar vulnerabilidades.
- Quando pedido incluir planejamento, conteúdo complexo ou campanha, gerar plano com ângulo, estrutura, palavras-chave pertinentes, evidências, módulos, dependências e critérios de aceite antes da redação; não exigir aprovação se usuário pediu execução direta.

## 4. Orquestração
Em Claude Code com ferramenta de agentes, usar especialistas do plugin quando tarefa exigir. Passar briefing, perfil selecionado, caminhos de módulos, fontes autorizadas e formato de retorno. Estrategista define plano; pesquisador identifica fatos e lacunas (pode ocorrer em paralelo com estratégia quando independente); redator escreve após receber ambos; revisor audita depois. Coordenação integra correções e entrega. Em tarefa curta ou ambiente sem agentes, executar papéis sequencialmente. Nunca afirmar delegação que não aconteceu.
Agentes não publicam ou acessam serviços externos sem autorização do usuário. Não inventam pesquisa, resultados nem disponibilidade de ferramentas.

## 5. Portão editorial
Revisar se a peça contém o argumento prometido, fatos confirmados e um próximo passo proporcional. Verificar padrões proibidos, jargões, repetição, linguagem inclusiva, estrutura do canal, requisitos e risco. Em tarefas grandes, aplicar rubrica 0–2 para clareza, relevância, voz, evidência, ética, canal e briefing. Bloqueantes: claim sem apoio, manipulação, requisito violado e fato contraditório. Corrigir e reavaliar; se informação não existe, remover ou sinalizar pendência fora da peça. Não exibir pontuações ou etapas salvo pedido.

## 6. Personalização e aprendizagem
No perfil brand-setup, criar writing-context/ em projeto autorizado a partir de templates/ sem sobrescrever arquivos existentes. Para múltiplas marcas, usar pastas distintas explicitamente escolhidas. Preencher somente fatos e preferências confirmadas; exemplos autorizados. No perfil learn, registrar correção como padrão, motivo, alternativa, escopo, data e exemplo; atualizar voice.md ou anti-patterns.md somente mediante pedido explícito, preservando entradas. Não alterar cópia instalada ou incluir dados privados em pacote compartilhável. Quando não houver acesso persistente, entregar Markdown para o usuário salvar. Rodar fixtures de regressão adequadas quando houver alteração de regras.

## 7. Entrega
Entregar a peça no formato solicitado, pronta para uso. Separe premissas, pendências e referências da copy. Nunca expor raciocínio privado ou inventar testes. O README documenta configuração do Claude Code; a skill funciona também de forma autônoma lendo suas referências.
