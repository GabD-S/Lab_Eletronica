# Relatório 4 — parte de Gabriel

## Envio ao Overleaf

1. Copie o conteúdo de `relatorio_final.tex` para o arquivo principal do seu projeto (`relatorio-roteiro4.tex`, conforme a captura enviada).
2. Envie a pasta `gabriel/` para o mesmo nível do arquivo principal. Os caminhos no texto já são `gabriel/nome_do_arquivo`.
3. Preserve `estilo-relatorio.tex`, `logo-unb.png` e as pastas `ana/`, `bancada/` e `montagem/` existentes no Overleaf.
4. Compile com pdfLaTeX. Os gráficos em PDF não precisam de conversão SVG nem de shell escape.

O ZIP `gabriel_overleaf.zip` contém o texto atualizado, esta orientação e a pasta de figuras.

## Conteúdo incluído

- Quatro pendências de Gabriel preenchidas: dimensionamento E12, metodologia e esquemáticos dos itens 1–6, resultados e discussão comparativa.
- Teoria complementada: casamento das razões do subtrator, CMRR, ganho diferencial com R6 desigual, carga do filtro, máximo e cortes da cadeia e conversão de modo comum em diferencial.
- Resumo e conclusão incluem os resultados de Gabriel.
- As seis imagens `item_1_gui.png` a `item_6_gui.png` foram inspecionadas: correspondem ao Lab 4 de Gabriel, matrícula 211056000.
- Gráficos gerados dos dados das simulações reproduzidas em pasta temporária: itens 1/2, item 3, Bode do item 4 e ECG dos itens 5/6.
- Dados e descrição da bancada preservados conforme orientação de Gabriel. A especificação de bancada do PDF local diverge do registro da equipe; não foi usada para substituir o que foi efetivamente registrado, pois houve relato de atualizações pelo professor.

## Verificação

Os seis arquivos foram simulados novamente com LTspice pelo wrapper, em cópias temporárias. Os netlists passaram pela auditoria de componentes, alimentação, nós e ordem dos terminais. Resultados principais reproduzidos: ganho 980,8117; cortes 0,098999/40,9924 Hz; QRS médio local 0,877320 V; rede residual introduzida 0,228817 V de pico.

O documento foi compilado duas vezes com o estilo oficial disponível no repositório, sem erros ou referências indefinidas. As figuras de Gabriel foram inspecionadas no PDF. Há 28 imagens externas de Ana/bancada/montagem que não estão nesta cópia local; somente na compilação temporária elas foram substituídas por caixas identificadas. O `.tex` entregue mantém as referências originais, sem substituições. Assim, a validação local não substitui a conferência final com esses arquivos no Overleaf.

A captura do item 4 foi confrontada com o netlist atual: a topologia e os valores usados no relatório coincidem, e os resultados foram reproduzidos. Seu arquivo atual não coincide com o hash histórico em `Verificacao/SHA256SUMS`; essa lista histórica não foi alterada.

Nenhum dado experimental ausente foi preenchido com valores inventados. As limitações experimentais já descritas no relatório permanecem.
