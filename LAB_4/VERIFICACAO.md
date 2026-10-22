# Roteiro 4 — simulação individual verificada

Gabriel de Sousa — matrícula **211056000** — Turma 04. Validação em 01/10/2026, usando **LTspice 26.0.2 para Windows pelo wrapper**, em cópias temporárias. Os seis esquemáticos foram realmente simulados, os netlists lidos e os sete desenhos/símbolos abertos e inspecionados na interface. Os arquivos em LAB_4 são idênticos às versões validadas; as assinaturas estão em `Verificacao/SHA256SUMS`.

## Arquivos para o portal

| Item | Arquivo | Ensaio |
|---|---|---|
| 1 | [item_1.asc](item_1.asc) | Instrumentação discreta, diferencial, transiente de 200 ms |
| 2 | [item_2.asc](item_2.asc) | Modo comum, resistores iguais e R6 = 12 kΩ |
| 3 | [item_3.asc](item_3.asc) | Passa-altas com não inversor e inversor; AC |
| 4 | [item_4.asc](item_4.asc) | Resposta AC da cadeia completa |
| 5 | [item_5.asc](item_5.asc) | ECG dos arquivos fornecidos; transiente de 3 s |
| 6 | [item_6.asc](item_6.asc) | Eletrodos de 100 kΩ/1 kΩ e cabos de 10 pF; 3 s |
| 7 | [item_7.asy](item_7.asy) | Símbolo INA118, oito terminais |

Manter `TL064.asy`, `ene0046.lib`, `braco_esquerdo.txt` e `braco_direito.txt` na mesma pasta dos esquemáticos. A biblioteca e as fontes PWL são referenciadas pelo nome, sem caminho absoluto. O TL064 é uma cópia **inalterada** do símbolo do Roteiro 3; portanto o item 8 opcional não é necessário. O símbolo INA118 do item 7 é utilizado nos itens 4–6 e foi validado nesses circuitos.

## Especificação e componentes

EF = 56, GH = 00 → 80, I = 0. Alvos: G1 = 13, fHP = 0,1 Hz, ganho total próximo de 1000 e fLP = 40 Hz. A faixa **específica do R4** é E12 de 1 kΩ a 2,2 MΩ; o limite genérico de 82 kΩ do CLAUDE.md não atenderia a este filtro.

| Rede | Componentes E12 | Resultado ideal |
|---|---|---|
| Instrumentação discreta | R1–R6 = 10 kΩ; Rg = 1,8 kΩ | 1 + 20k/1,8k = 12,1111 |
| INA118 | RG = 3,9 kΩ | 1 + 50k/3,9k = 13,8205 |
| Passa-altas | 1,5 MΩ + 100 kΩ; C = 1 µF | 0,0994718 Hz |
| Não inversor | Rf = 56 kΩ + 15 kΩ; Rg = 1 kΩ | +72 |
| Inversor do item 3 | Rf = 39 kΩ + 33 kΩ; Rin = 1 kΩ | −72, mesmo módulo |
| Passa-baixas | R = 3,9 kΩ; C = 1 µF | 40,8090 Hz |

Ganho nominal da cadeia: **13,8205 × 72 = 995,0769**. Nenhuma perna usa mais de dois resistores em série. Todas as seções usam ±15 V, com a fonte negativa de 15 V invertida.

## Resultados medidos nas simulações

| Resultado | Especificado / previsto | Medido | Desvio relevante |
|---|---|---|---|
| Item 1, módulo do ganho diferencial | 13 | **12,08169** | −7,06% do alvo |
| Item 2, ganho comum casado | 0 ideal | **3,37072 × 10⁻⁵** | 33,71 µV pico para entrada de 1 V |
| Item 2, ganho comum com R6 = 12 kΩ | 1/11 = 0,0909091 | **0,09082349** | −0,094% do cálculo |
| Item 3, não inversor a 10 Hz | 72 | **71,1431** | −1,19% |
| Item 3, corte não inversor | 0,1 Hz | **0,099467 Hz** | −0,53% do alvo |
| Item 3, inversor a 1 kHz | módulo nominal 72 | **70,8032** | Ainda há atenuação do HP em 1 kHz |
| Item 3, corte inversor | 159,254 Hz ideal | **159,697 Hz** | Referência nominal 72/√2 |
| Item 4, ganho máximo da cadeia | 1000 | **980,8117** | −1,92% |
| Item 4, corte inferior | 0,1 Hz | **0,098999 Hz** | −1,00% |
| Item 4, corte superior | 40 Hz | **40,9924 Hz** | +2,48% |
| Item 5, QRS relativo à linha de base | aproximadamente 1 V | **0,864–0,892 V** | −13,58% a −10,79% |

Os resultados definidos pela matrícula permanecem dentro dos **15%** admitidos no roteiro. As fontes do item 1 têm exatamente 10 Hz e 0,5 mV de pico por braço, com fase oposta; item 2 tem 60 Hz e 1 V de pico. As varreduras e os tempos seguem o roteiro. A saída do item 1 tem sinal negativo para a convenção esquerda menos direita, pois o subtrator implementa direita menos esquerda; o módulo do ganho é o solicitado.

Os cortes da cadeia foram interpolados em frequência logarítmica a −3 dB do máximo observado (em aproximadamente 1,995 Hz). O ganho em 10 Hz é **954,89**, menor que o máximo porque o passa-baixas já atenua nessa frequência. Os ganhos finitos dos modelos explicam a pequena diferença em relação ao ganho ideal de 995,08.

### Rejeição de modo comum

Com resistores iguais, o circuito ideal tem ganho comum zero e rejeição infinita. O modelo TL064 produz o pequeno resíduo medido: usando o ganho diferencial medido, CMRR ≈ **111,09 dB**. Com R6 = 12 kΩ, o ganho diferencial ideal muda para `(23/22) × 12,1111 = 12,6616`; CMRR ideal = **42,88 dB**. O grande aumento da saída comum confirma que o casamento das razões do subtrator determina a rejeição. O valor finito do modelo não representa uma garantia de CMRR de uma montagem real.

### Carregamento do passa-altas

No não inversor, a alta impedância de entrada preserva o corte de 0,09947 Hz. No inversor, Rin = 1 kΩ aparece como carga para o filtro: `1,6 MΩ || 1 kΩ = 999,375 Ω`, deslocando o corte para **159,254 Hz**. A 10 Hz o módulo simulado é só **4,5114**, em vez de 71,1431 no não inversor. O inversor mantém ganho nominal de módulo 72 em banda, mas a varredura limitada a 1 kHz não chega à assíntota ideal: o corte medido foi referenciado explicitamente ao ganho nominal. Usar o módulo observado em 1 kHz como referência daria cerca de 154,50 Hz.

### ECG e contínuo

O INA amplifica a diferença entre eletrodos, incluindo o contínuo diferencial de aproximadamente 0,32 V: sua saída fica perto de **4,42 V**. Rejeita a rede comum, mas não remove esse contínuo. O capacitor do passa-altas bloqueia o contínuo; a etapa TL064 amplifica o ECG; o passa-baixas reduz o conteúdo de alta frequência e arredonda o QRS.

Os quatro picos R ocorrem perto de 0,3336, 1,1671, 2,0004 e 2,8332 s. A amplitude foi medida descontando a média da saída a **65 ms antes e depois de cada R**: 0,864191; 0,892062; 0,879363; 0,873664 V (média **0,877320 V**). O máximo absoluto de 1,0194 V inclui a linha de base e não substitui a amplitude local do QRS. A filtragem do QRS, o ganho finito dos modelos e a variação lenta da fonte explicam a diferença em relação a 1 V.

Não há saturação: a saída INA fica aproximadamente entre **4,414 e 4,440 V** no item 5. O maior valor do estágio de ganho do item 6 é cerca de 1,42 V. Ambos os transientes chegam efetivamente a **3,000 s**. A análise sem `uic` calcula o ponto de operação inicial, deixando o capacitor HP inicialmente carregado pelo contínuo dos eletrodos.

### Eletrodos desiguais e rede

A resistência desigual, combinada com a capacitância das entradas, converte modo comum em diferença. O modelo fornecido acrescenta **4 pF em cada entrada**, além dos 10 pF do cabo. Para modo comum de 0,790636 V pico, a estimativa `Vcm × 2π60 × (100k−1k) × 14pF` resulta em aproximadamente **0,413 mV diferencial**, coerente com os **0,414 mV** simulados. Considerar só os 10 pF subestimaria esse efeito.

Para isolar a rede introduzida, foi interpolado o item 5 nos instantes do item 6 e ajustada a componente de 60 Hz de **item 6 menos item 5**, entre 1 e 3 s. Resultado: **406,90 mV pico antes** do passa-baixas e **228,82 mV pico depois**. O filtro transmite 0,56235 da amplitude: **−5,00 dB**, ou remoção de 43,77%. Portanto ainda sobra interferência visível. Um ajuste de 60 Hz diretamente no item 5 inclui conteúdo do ECG e efeitos da janela finita, e não deve ser apresentado como vazamento puro da rede.

## Critérios conferidos e evidências

- Uma única análise ativa em cada `.asc`; comandos gravados como SPICE directive.
- Nome e matrícula como Comment em todos os esquemáticos.
- Resistores E12 na faixa do R4, dois no máximo por perna; filtros de 1 µF.
- Nós descritivos; netlists sem `NC_xx` ou nós automáticos `N00x`.
- INA118: `Prefix X`, `Value INA118`, `ModelFile ene0046.lib`; ordem **IN+, IN−, V+, V−, OUT, REF, RG1, RG2**.
- TL064: ordem **IN−, OUT, IN+, V+, V−**, conferida contra o modelo.
- Biblioteca atualizada e fontes PWL originais preservadas.
- Netlists e resultados auditados; capturas da GUI inspecionadas após correção de colisões.

[Bode](Verificacao/bode.svg), [ECG e comparação dos eletrodos](Verificacao/ecg.svg), [dados numéricos](Verificacao/resultados.txt) e [auditoria](Verificacao/auditoria.txt).

Capturas: [1](Verificacao/item_1_gui.png), [2](Verificacao/item_2_gui.png), [3](Verificacao/item_3_gui.png), [4](Verificacao/item_4_gui.png), [5](Verificacao/item_5_gui.png), [6](Verificacao/item_6_gui.png), [7](Verificacao/item_7_gui.png).

Nenhuma medição de bancada foi inventada. Este conjunto cobre a etapa individual de simulação; o relatório de equipe exige os dados experimentais posteriores.

## Reproduzir a execução

Execute a partir da raiz do repositório. O teste é feito numa nova pasta temporária para não deixar artefatos SPICE no projeto:

```bash
r4_teste=$(mktemp -d /tmp/r4-validacao.XXXXXX)
cp LAB_4/item_*.asc LAB_4/item_7.asy LAB_4/TL064.asy LAB_4/ene0046.lib LAB_4/braco_*.txt "$r4_teste/"
for r4_item in 1 2 3 4 5 6; do
  (cd "$r4_teste" && /home/ia/.local/bin/ltspice -b "item_${r4_item}.asc")
done
python3 LAB_4/Verificacao/auditar.py "$r4_teste"
python3 LAB_4/Verificacao/analisar.py "$r4_teste"
python3 LAB_4/Verificacao/medir_qrs.py "$r4_teste"
python3 LAB_4/Verificacao/medir_rede.py "$r4_teste"
python3 LAB_4/Verificacao/gerar_graficos.py "$r4_teste" "$r4_teste/graficos"
```

Os leitores usam somente a biblioteca padrão do Python e interpretam o `.raw` produzido pelo LTspice. A inspeção visual requer abrir os `.asc` e o `.asy` na GUI; os scripts não substituem esse passo. Para encerrar a GUI, use `WINEPREFIX=$HOME/.wine-ltspice wineserver -k`.
