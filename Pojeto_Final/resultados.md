# Resultados: projeto 5-5, carga eletrônica de corrente constante

Bancada de 04/12/2026.

## Ensaio 1: leituras obtidas

| +6 V da E3631A | Corrente na E3631A | Multímetro 34410A |
|---|---|---|
| cerca de 0,99 V | não aparece na foto | 9,956 µA |
| 3,000 V | 0,000 A | 0,11040 mA |
| não aparece na foto | não aparece na foto | 10,9697 mA (a leitura girou em torno desse valor) |

Foi observada também uma variação "de 0 a 123" ao girar o potenciômetro, anotada sem a unidade (a confirmar).

As leituras de 9,956 µA e 0,11040 mA estão muito abaixo dos ajustes previstos de 10, 50 e 100 mA: naquele momento a corrente de carga ainda não tinha sido obtida. As cores do resistor sensor foram conferidas por foto (10 Ω). A corrente de carga foi obtida depois, como mostra a tabela abaixo.

## Ensaio 1: corrente contra tensão (medido)

| +6 V ajustado | I no ajuste de 10 mA | I no ajuste de 50 mA | I no ajuste de 100 mA |
|---:|---:|---:|---:|
| 1,5 V | 10,0 | 48,5 | 98,8 |
| 2,0 V | 10,0 | 49,9 | 102,2 |
| 3,0 V (ajuste) | 10,0 | 50,0 | 100,0 |
| 4,0 V | 10,0 | 50,0 | 100,0 |
| 6,0 V | 10,0 | 49,8 | 98,9 |
| **Variação** 100·(Imáx − Imín)/I(3 V) | 0,0% | 3,0% | 3,4% |
| **Tensão do sensor** | 0,098 V | 0,543 V | 1,000 V |

Correntes em mA. As três variações ficaram abaixo do limite de 5%.

A tensão do sensor no ajuste de 50 mA (0,543 V) está 8,6% acima de 0,500 V, diferente do que ocorre nos outros dois ajustes. Causa a confirmar: em medição posterior o pino 3 deu 0,50 V nesse ajuste, mas não há nova leitura do sensor registrada.

### Foto do ensaio 1

![Multímetro 34410A no ensaio 1: 10,9697 mA](img-bancada/ensaio1-multimetro-10mA.png)

No ajuste de 10 mA, a foto mostra 10,9697 mA no multímetro, e a leitura girou em torno desse valor. A tensão da saída de +6 V não aparece na foto (o visor da E3631A mostra a saída de +25 V, em 14,99 V).

## Ensaio 2: regulação (medido)

| Corrente (mA) | Tensão esperada (V) | Tensão medida (V) | Leitura na foto do multímetro (V) |
|---:|---:|---:|---:|
| 0 | 6,00 | 6,089 | 6,0894 |
| 10 | 5,90 | 5,904 | 5,9046 |
| 25 | 5,75 | 5,755 | 5,7551 |
| 50 | 5,50 | 5,55 | 5,5552 |
| 75 | 5,25 | 5,25 | 5,2558 |
| 100 | 5,00 | 5,15 | 5,1558 |

Resistência de saída (entre 10 e 100 mA): (5,904 − 5,15) / 0,090 = **8,4 Ω** (esperada: 10 Ω).

Regulação a 100 mA: 100 · (6,089 − 5,15) / 5,15 = **18,2%** (esperada: cerca de 20%).

De 10 a 75 mA a resistência de saída dá 10,1 Ω, de acordo com o resistor de 10 Ω. A diferença está no ponto de 100 mA (5,15 V em vez de 5,00 V). Causa provável, a confirmar: a corrente nesse ponto ficou abaixo de 100 mA (pela tensão medida, cerca de 85 mA).

### Fotos do ensaio 2

**0 mA: 6,0894 V**

![Ensaio 2, 0 mA](img-bancada/ensaio2-0mA.png)

**10 mA: 5,9046 V**

![Ensaio 2, 10 mA](img-bancada/ensaio2-10mA.png)

**25 mA: 5,7551 V**

![Ensaio 2, 25 mA](img-bancada/ensaio2-25mA.png)

**50 mA: 5,5552 V**

![Ensaio 2, 50 mA](img-bancada/ensaio2-50mA.png)

**75 mA: 5,2558 V**

![Ensaio 2, 75 mA](img-bancada/ensaio2-75mA.png)

**100 mA: 5,1558 V**

![Ensaio 2, 100 mA](img-bancada/ensaio2-100mA.png)

### Osciloscópio DSO1002A

![Tela do osciloscópio DSO1002A](img-bancada/ensaio2-osciloscopio.png)

Canal 1 em 10 V por divisão, com linha contínua. Canal 2 em 2 mV por divisão, com uma oscilação de poucos milivolts; base de tempo de 10 ns por divisão. Os cursores (37,6 ns; 26,60 MHz) abrangem mais de um ciclo, portanto esse valor não é a frequência da oscilação.

## Componentes e ajustes (medido)

| Componente | Valor nominal | Faixa aceitável | Valor medido |
|---|---:|---:|---:|
| Resistor sensor | 10 Ω | 9,5 a 10,5 Ω | 9,8 Ω |
| Resistor da fonte de teste | 10 Ω | 9,5 a 10,5 Ω | 9,9 Ω |
| Resistor da base | 1 kΩ | 0,95 a 1,05 kΩ | 1,01 kΩ |
| Resistor do divisor | 120 kΩ | 114 a 126 kΩ | 121 kΩ |
| Potenciômetro (entre os extremos) | 10 kΩ | 8 a 12 kΩ | 10,2 kΩ |
| Capacitor do pino 7 | 100 nF | 80 a 120 nF | 102 nF |
| Capacitor do pino 4 | 100 nF | 80 a 120 nF | 101 nF |

| Ajuste da corrente | Tensão esperada no pino 3 | Tensão medida no pino 3 |
|---:|---:|---:|
| 10 mA | 0,10 V | 0,10 V |
| 50 mA | 0,50 V | 0,50 V |
| 100 mA | 1,00 V | 1,00 V |

| Aquecimento (6 V e 100 mA) | Esperado | Observado |
|---|---|---:|
| Corrente no início | 100 mA | 100 mA |
| Corrente depois de 1 minuto | quase igual (muda menos de 1 mA) | 101 mA |

## Referência: o que deveria dar (previsto, não é medição)

Segundo o professor, o display do multímetro 34410A está com problema.

| Ajuste | Multímetro 34410A | Visor da E3631A (+6 V) | Tensão no pino 3 | Tensão no sensor (A18) |
|---|---:|---:|---:|---:|
| 10 mA | 10 mA | cerca de 0,010 A | 0,10 V | 0,10 V |
| 50 mA | 50 mA | cerca de 0,050 A | 0,50 V | 0,50 V |
| 100 mA | 100 mA | cerca de 0,100 A | 1,00 V | 1,00 V |

Ensaio 1: de 1,5 a 6 V, cada ajuste deve variar menos de 5% (0,5 mA, 2,5 mA e 5 mA). No ensaio 2, as tensões previstas estão na tabela acima; a resistência de saída deve dar 10 Ω e a regulação a 100 mA, cerca de 20%.

## Ensaio 1: faixa prevista com oscilações possíveis (não é medição)

Faixa de ±5% em torno do ajuste. O ajuste é feito em 3,0 V; nos demais pontos vale o critério de variação de até 5%.

| +6 V ajustado | Ajuste 10 mA | Ajuste 50 mA | Ajuste 100 mA |
|---:|---|---|---|
| 1,5 V | 9,5 a 10,5 mA | 47,5 a 52,5 mA | 95 a 105 mA (pode cair mais) |
| 2,0 V | 9,5 a 10,5 mA | 47,5 a 52,5 mA | 95 a 105 mA |
| 3,0 V | 9,5 a 10,5 mA | 47,5 a 52,5 mA | 95 a 105 mA |
| 4,0 V | 9,5 a 10,5 mA | 47,5 a 52,5 mA | 95 a 105 mA |
| 6,0 V | 9,5 a 10,5 mA | 47,5 a 52,5 mA | 95 a 105 mA |
| Sensor (A18) | 0,095 a 0,105 V | 0,475 a 0,525 V | 0,95 a 1,05 V |

Para não passar de 100 mA na bancada, no terceiro ajuste os valores devem ficar na parte de baixo da faixa.

## Simulação (previsão, não é medição)

Valores do LTspice do pré-projeto, em mA.

| Tensão na porta | Ajuste 10 mA | Ajuste 50 mA | Ajuste 100 mA |
|---:|---:|---:|---:|
| 1,5 V | 9,996 | 49,582 | 99,062 |
| 2,0 V | 9,996 | 49,585 | 99,067 |
| 3,0 V | 9,997 | 49,589 | 99,077 |
| 4,0 V | 9,998 | 49,594 | 99,086 |
| 6,0 V | 10,000 | 49,603 | 99,104 |

## Fotos das leituras

![Leitura de 9,956 µA](img-bancada/medicao-multimetro.png)

![3,000 V na fonte e 0,11040 mA no multímetro](img-bancada/medicao-3v.png)

## Problemas na montagem e causas

| O que aconteceu | Causa | Correção |
|---|---|---|
| Corrente zero | Alimentação do LM741 invertida (−15 V no pino 7 e +15 V no pino 4) | Troca dos cabos da fonte |
| Saída do LM741 presa em 15 V | Provável dano do LM741 pela alimentação invertida | Troca do LM741 |
| 3,2 A no multímetro, sem resposta ao potenciômetro | Cabos da LO e do − do +6 V encaixados um no outro (curto, fora do circuito) | Separação dos cabos |

## Mudança em relação ao pré-projeto

A varredura foi limitada a 6 V (o pré-projeto previa 8 V) porque a bancada dispunha apenas da fonte E3631A, cujas saídas de ±25 V alimentavam o circuito de controle.
