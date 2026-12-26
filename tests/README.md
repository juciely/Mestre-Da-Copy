# Testes editoriais 2.0

Execute python tests/validate.py na raiz descompactada para checar manifesto, módulos, roteamento, atalhos, agentes, templates, fixtures e padrões lexicais. O script usa somente Python padrão e não envia dados à rede. As seis amostras lexicais são exemplos escritos, não saídas de execução do Claude.

Para regressão comportamental real, inicie o Claude Code com o plugin carregado, crie um projeto temporário sem dados privados e execute os 20 prompts de editorial-fixtures.json usando o perfil /mestre-da-copy:<profile>. Compare cada saída ao campo expected, confirme que o fluxo carregou os módulos selecionados quando observável, e registre PASS/FAIL com evidência. Para brand-setup e learn, verifique arquivos locais e ausência de sobrescrita. Para team-plan, verifique que não produziu peça final indevida. Não reporte teste nativo se não houve execução.

A análise lexical é deliberadamente estreita: não detecta toda promessa enganosa, ironia, contexto, citação legítima ou qualidade estratégica. Use auditoria humana ou independente para avaliar casos reais.
