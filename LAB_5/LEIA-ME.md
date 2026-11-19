# Roteiro 5 — Gabriel de Sousa, 211056000

Simulação individual, Turma 04. Roteiro de 19/10/2026.

## Arquivos para o portal

Enviar `item_1.asc` a `item_6.asc`. Todos são independentes e usam apenas símbolos e modelos nativos do LTspice. Não precisam de `ene0046.lib`.

Os `.plt` são configurações opcionais dos gráficos: mantenha-os junto dos `.asc` para visualizar os sinais após simular. Não são necessários para executar os circuitos. Os gráficos começam em 20 ms, depois do primeiro período. As medidas automáticas usam os dois últimos períodos completos, de 66,666667 a 100 ms.

| Item | Circuito | Sinais do gráfico |
|---|---|---|
| 1 | Meia onda, sem filtro | V(vin), V(vout_carga) |
| 2 | Meia onda, 1,2 µF | V(vout_carga), I(D1) |
| 3 | Meia onda, 12 µF | V(vout_carga), I(D1) |
| 4 | Ponte, sem filtro | V(ac_p,ac_n), V(vout_carga) |
| 5 | Ponte, 1,2 µF | V(vout_carga), I(D1) |
| 6 | Ponte, 1,2 µF, RS = 1 kΩ e zener | V(vfiltro), V(vout_carga), −I(DZ) |

Na ponte a fonte é flutuante: os rótulos iguais `ac_p` e `ac_n` conectam eletricamente a fonte aos pontos médios dos dois braços. O terra está no retorno da carga. D1/D2 conduzem no semiciclo positivo e D3/D4 no negativo. A corrente de regulação é `−I(DZ)`, pois o zener trabalha em reverso.

## Dimensionamento

- AB = 21: 21 Vpp, 10,5 V de pico, 60 Hz.
- 10,5/√2 = 7,4246 V: zener nominal de 7,5 V, modelo nativo `BZX84C7V5LY`.
- Último dígito I = 0 → adotar 1: IL = 100 µA.
- RL ideal = 75 kΩ → E12 mais próximo: **82 kΩ**. Corrente nominal efetiva = 91,46 µA (−8,54%).
- C mínimo = 100 µA/(60 × 1,5 V) = 1,111 µF → **1,2 µF**; dez vezes maior = **12 µF**.
- Item 5: Vmin = 8,783861 V. RS calculado = (8,783861 − 7,5)/(0,1 + 1) mA = 1,167 kΩ → E12 imediatamente inferior: **1 kΩ**.

## Resultados medidos no LTspice 26.0.2

| Item | Saída mínima (V) | Saída máxima (V) | Média (V) | Ripple do filtro (Vpp) |
|---|---:|---:|---:|---:|
| 1 | −0,01034 | 9,98876 | 3,10300 | — |
| 2 | 8,56033 | 9,96674 | 9,27167 | 1,40642 |
| 3 | 9,74773 | 9,90406 | 9,82643 | 0,15634 |
| 4 | −0,00046 | 9,48130 | 5,74441 | — |
| 5 | 8,78386 | 9,42113 | 9,11354 | 0,63727 |
| 6 | 7,27000 | 7,47703 | 7,43133 | 0,20704 |

O pequeno valor negativo nos retificadores sem filtro decorre do modelo não ideal do diodo. No item 1, a queda de pico é 0,51124 V; na ponte sem filtro, 1,01870 V. As médias ideais sem queda de diodo são 3,34225 V e 6,68451 V; as diferenças resultam da queda e do intervalo sem condução dos diodos reais.

A equação simplificada prevê ripple de 1,38889 V (item 2), 0,13889 V (item 3) e 0,69444 V (item 5), usando IL nominal. A carga é resistiva: a corrente real muda com a tensão e não permanece em 100 µA. Isso explica parte das diferenças, inclusive o desvio de 12,56% no item 3. A razão ripple5/ripple2 é 0,4531. Os picos de corrente em D1, em regime, são 2,266 mA (item 2), 4,723 mA (item 3) e 1,320 mA (item 5).

## Ressalva técnica do item 6

**O circuito segue os valores prescritos pelo cálculo das seções 3.2–3.5, mas NÃO mantém IZ ≥ 1 mA no vale.**

A equação de RS usa Vmin do item 5, medido apenas com RL. Ao acrescentar o regulador, sua corrente descarrega mais rapidamente o mesmo capacitor de 1,2 µF. No item 6, o filtro passa a variar de 7,36015 a 9,28041 V, com ripple de 1,92026 Vpp; o zener recebe de **1,501 µA a 1,712 mA**. No vale ele sai da região de regulação forte. A saída média é 7,43133 V e o ripple residual é 0,20704 Vpp, 10,78% do ripple na entrada do regulador (redução de 89,22%).

Portanto, não é possível afirmar conformidade integral com a condição de corrente mínima. Os seis arquivos preservam o procedimento literal do roteiro; não foi aumentado silenciosamente o capacitor do item 6. Convém apresentar esta incompatibilidade ao professor, sobretudo pela exigência de resultados da seção 6.

Ensaio diagnóstico com 12 µF, mantendo RS = 1 kΩ: ripple de saída de 4,881 mVpp e IZ mínimo de 0,912 mA. Melhora a regulação, mas ainda fica abaixo de 1 mA. Este ensaio não substitui o arquivo de entrega.

Com a carga retirada (aproximada por 1 TΩ), a potência máxima simulada no zener foi **13,482 mW**. A estimativa conservadora com o pico do item 5 é 7,5 × (9,42113 − 7,5)/1000 = **14,408 mW**, abaixo dos limites de 250 mW e 500 mW citados no roteiro. A comparação de limites não equivale a uma simulação do modelo 1N754.

## Verificação

Os seis arquivos finais foram simulados em cópia temporária. Os netlists foram conferidos quanto à topologia, polaridade dos diodos, valores, fonte, ausência de nós soltos e única análise ativa. Cada esquema foi aberto na interface e sua captura inspecionada, com correção das colisões de texto encontradas. Evidências em `Verificacao/`: capturas, resultados numéricos, resumo da auditoria e hashes dos `.asc`.

Arquivos `.raw`, `.net` e `.log` permanecem apenas em `/tmp/lab5-validacao/`. Nenhum comando Git foi executado.
