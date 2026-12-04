# Guia de bancada: projeto 5-5, carga eletrônica de corrente constante

**Gabriel de Sousa · 211056000 · Turma 04 · Equipe 1.** Os valores "previstos" vêm da simulação do pré-projeto ([tex/pre-projeto.tex](tex/pre-projeto.tex)), não de medição. Bancada: 27/11 e 04/12. Leve o pré-projeto.

| O que você deve ver | Previsto |
|---|---:|
| Tensão de referência no pino 3 do LM741 (cursor em 9 / 43 / 87%) | 0,10 / 0,50 / 1,00 V |
| Tensão do sensor, no emissor (ajustes de 10 / 50 / 100 mA) | 0,10 / 0,50 / 1,00 V |
| Variação da corrente de 1,5 a 6 V | menos de 5% (simulação: 0,06%) |
| Tensão da fonte de 6 V + 10 Ω a 100 mA | 5,00 V |
| Resistência de saída da fonte | 10 Ω |

## Componentes

| Qtd | Componente | Valor | Quem fornece |
|---:|---|---|---|
| 1 | Amplificador operacional LM741 | DIP-8 | laboratório |
| 1 | Transistor BD139 | TO-126 | você |
| 1 | Potenciômetro | 10 kΩ linear | você |
| 1 | Resistor do divisor | 120 kΩ (marrom, vermelho, amarelo, dourado) | laboratório |
| 1 | Resistor da base | 1 kΩ | laboratório |
| 2 | Resistor sensor e resistor da fonte de teste | 10 Ω | laboratório |
| 2 | Capacitores de filtro (pinos 7 e 4) | 100 nF cerâmico, ≥ 25 V | laboratório |

| Instrumento | Uso |
|---|---|
| Fonte E3631A | ±15 V do controle (saídas +25 V e −25 V ajustadas) e saída de +6 V do ensaio 2. Todas dividem o terminal COM. |
| Saída de +6 V da E3631A | Ensaio 1. O pré-projeto previa 8 V, mas a bancada não tem uma segunda fonte. |
| Multímetro 34410A | Resistores e capacitores. Depois, amperímetro em série com a porta. |
| Osciloscópio DSO1002A | Canal 1 na tensão da porta e canal 2 na tensão do sensor. |
| Gerador 33220A | Não é usado neste projeto. |

## Legenda dos nomes

| Nome no guia | Sigla no esquema | O que é |
|---|---|---|
| Amplificador operacional LM741 | U1 | Circuito integrado de 8 pinos que controla o transistor |
| Transistor BD139 | Q1 | Transistor que absorve a corrente da fonte testada |
| Potenciômetro de 10 kΩ | P1 | Ajuste da corrente: o pino central é o cursor |
| Resistor do divisor (120 kΩ) | RT | Em série com o potenciômetro, fixa a faixa da tensão de referência |
| Resistor da base (1 kΩ) | RB | Entre a saída do LM741 e a base do BD139 |
| Resistor sensor (10 Ω) | RS | Entre o emissor do BD139 e o COM. Converte corrente em tensão |
| Resistor da fonte de teste (10 Ω) | R_fonte | Em série com a fonte de 6 V no ensaio 2 |
| Capacitor do pino 7 (100 nF) | C1 | Filtro de alimentação do +15 V |
| Capacitor do pino 4 (100 nF) | C2 | Filtro de alimentação do −15 V |
| Tensão de referência | V_ref | Tensão no pino 3 do LM741, definida pelo potenciômetro |
| Tensão do sensor | V_S | Tensão no emissor do BD139 (pino 2 do LM741). Vale a tensão de referência quando o circuito regula |
| Tensão do terminal | V_term | Tensão da fonte de 6 V depois do resistor de 10 Ω |
| Tensão em vazio | V0 | Tensão da fonte sem carga |
| Resistência de saída | Ro | Quanto a tensão da fonte cai por ampère retirado |
| Regulação | Reg | Queda percentual da tensão da fonte entre vazio e carga |
| COM | COM | Terminal comum da fonte, a referência (0 V) de todo o circuito |
| Porta (+) e Porta (−) | | Os dois pontos de saída da carga, fileiras da protoboard (não são terminais de instrumento): o positivo vai ao coletor, o negativo ao COM |
| Tensão constante | CV | Modo da fonte em que ela mantém a tensão ajustada. Se sair dele, atingiu o limite de corrente |
| Corrente contínua | CC | Modo do osciloscópio que mostra o nível de tensão |
| Corrente alternada | CA | Modo do osciloscópio que mostra só a oscilação |
| NC | NC | Pino sem ligação interna |

---

## Parte 1: medir os componentes (tudo desligado)

No 34410A, use os terminais da frente: botão **Front/Rear** normalmente solto; se o visor mostrar **Rear**, aperte-o uma vez. Ponta preta em **Input LO**, vermelha em **Input HI**.

| Componente | Como medir | Anotar |
|---|---|---|
| Cabos em curto | Tecla **Ω 2W**, encoste as duas pontas uma na outra | resistência dos cabos |
| Resistor sensor e resistor da fonte de teste (10 Ω) | **Ω 2W**, uma ponta em cada extremo, fora da placa | valor real de cada um (subtraia a resistência dos cabos) |
| Resistor da base e resistor do divisor | **Ω 2W** | valor real |
| Capacitores de filtro | **Shift** e depois **Freq** (capacitância) | valor real |
| Potenciômetro | **Ω 2W** entre os dois extremos | deve dar cerca de 10 kΩ |

Escolha os dois resistores de 10 Ω mais próximos de 10,00 Ω.

---

## Parte 2: montar e alimentar

**Pinos do LM741**, olhando de cima, com a marca (meia-lua ou ponto) para cima: pinos 1 a 4 na coluna da esquerda, de cima para baixo, e 5 a 8 na da direita, de baixo para cima.

| Pino | Função |
|---:|---|
| 1, 5, 8 | Deixe soltos (ajuste de offset e sem ligação) |
| 2 | Entrada inversora: tensão do sensor |
| 3 | Entrada não inversora: tensão de referência |
| 4 | −15 V |
| 6 | Saída |
| 7 | +15 V |

**Pinos do BD139:** face com o texto voltada para você, pinos para baixo, da esquerda para a direita: **1 emissor, 2 coletor, 3 base**. A parte metálica de trás é o coletor: **não a deixe encostar em fio, no COM ou em outra peça**.

Faça três trilhos na protoboard: +15 V, COM e −15 V.

| Componente | Liga em | Outra ponta |
|---|---|---|
| Fonte E3631A, terminal +25 V (ajustado para +15 V) | trilho +15 V | |
| Fonte E3631A, terminal −25 V (ajustado para −15 V) | trilho −15 V | |
| Fonte E3631A, terminal COM | trilho COM | |
| Resistor do divisor (120 kΩ) | trilho +15 V | extremo superior do potenciômetro |
| Potenciômetro (10 kΩ) | extremo inferior ao trilho COM | **cursor (pino central)** ao pino 3 do LM741 |
| LM741, pino 7 | trilho +15 V | |
| LM741, pino 4 | trilho −15 V | |
| Capacitor do pino 7 (100 nF) | pino 7 do LM741 | trilho COM, com perna curta e encaixado perto do LM741 |
| Capacitor do pino 4 (100 nF) | pino 4 do LM741 | trilho COM, com perna curta e encaixado perto do LM741 |
| LM741, pino 2 | nó da tensão do sensor | |
| BD139, emissor (pino 1) | nó da tensão do sensor | |
| Resistor sensor (10 Ω) | nó da tensão do sensor | trilho COM |
| LM741, pino 6 | resistor da base (1 kΩ) | base do BD139 (pino 3) |
| BD139, coletor (pino 2) | ponto Porta (+) da protoboard | |
| Ponto Porta (−) da protoboard | trilho COM | |

### Montagem furo a furo

Modelo que gira: abra [montagem-3d.html](montagem-3d.html) no navegador (precisa de internet). Clique numa linha da tabela para destacar a peça.

![Montagem vista de cima](img-bancada/montagem-cima.png)

![Montagem em perspectiva](img-bancada/montagem-persp.png)

**Posição da placa:** fileira 1 embaixo, perto de você; fileira 63 em cima. Colunas, da esquerda para a direita: J I H G F, vão, E D C B A. Os furos A–E de uma fileira são o mesmo ponto; os furos F–J são outro. Tudo fica no 1º bloco (o da esquerda), menos o potenciômetro, que fica no 2º.

**Trilhos:** **−15 V** na linha azul da ponta esquerda; **COM** na linha azul e **+15 V** na linha vermelha entre o 1º e o 2º bloco. Confira com o multímetro se cada trilho é contínuo de ponta a ponta; se for dividido no meio, una as metades com um fio.

**Mapas de furos** (sem fios por cima; use estes para encaixar):

![Furos do LM741](img-bancada/mapa-lm741.png)

![Furos do BD139, sensor e 120 kΩ](img-bancada/mapa-transistor.png)

![Furos do potenciômetro](img-bancada/mapa-potenciometro.png)

De perto, com os fios transparentes:

![Perto do LM741](img-bancada/perto-lm.png)

![Perto do BD139](img-bancada/perto-bd.png)

Monte com tudo desligado:

1. LM741 sobre o vão, **marca voltada para a fileira 1**: pinos 1 a 4 em E38–E41, pinos 5 a 8 em F41–F38.
2. Potenciômetro no 2º bloco, terminais na coluna H, fileiras 58, 56 (meio) e 54, eixo para a direita.
3. Marrom: J58 do 2º bloco ao COM. Amarelo: J56 do 2º bloco a B40. Azul: J54 do 2º bloco a B27.
4. Resistor de 120 kΩ de A27 ao +15 V.
5. BD139 na coluna E, face com texto voltada para a direita (trilho COM): emissor em E18, coletor em E19, base em E20.
6. Resistor de 10 Ω (sensor) de B18 ao COM.
7. Branco: D39 a D18.
8. Resistor de 1 kΩ de G40 a G34. Verde: H34 a D20.
9. Laranja: D19 a D12. As fileiras 12, lado A–E, são a **Porta (+)**. A **Porta (−)** é o trilho COM.
10. Vermelho: I39 ao +15 V. Roxo: A41 ao −15 V.
11. Capacitor de 100 nF do pino 7: de J39 a J37. Preto: I37 ao COM.
12. Capacitor de 100 nF do pino 4: de B41 ao COM.
13. Fonte E3631A: +15 V, COM e −15 V no alto dos três trilhos.
14. Antes de ligar, em **Ω 2W**: pino 2 do LM741 com o emissor perto de 0 Ω; +15 V, −15 V e COM sem curto entre si; metal do BD139 sem encostar em nada. Gire o potenciômetro até a resistência entre o terminal central e o do COM ficar perto de 0 Ω: essa é a posição de corrente zero.

Os cabos do osciloscópio terminam em fios que encaixam direto na placa: vermelho no furo indicado, preto no trilho COM. Menu **Ponta prova** em **1X**.

**Ensaio 1:** saída +6 V da fonte E3631A na entrada I do multímetro 34410A; terminal LO do multímetro em C12; terminal − do +6 V no trilho COM. Osciloscópio DSO1002A: canal 1 com o vermelho em B12 e o preto no COM; canal 2 com o vermelho em A18 e o preto no COM.

![Ensaio 1](img-bancada/ensaio1-cima.png)

**Ensaio 2:** tire o fio do +6 V que vai ao multímetro. Resistor de 10 Ω de C4 a C8; saída +6 V da fonte E3631A em A4; entrada I do multímetro 34410A em A8; terminal LO em C12; terminal − do +6 V no trilho COM. Osciloscópio DSO1002A: canal 1 com o vermelho em B8 e o preto no COM; canal 2 com o vermelho em A18 e o preto no COM.

![Ensaio 2](img-bancada/ensaio2-cima.png)

**Ligar a fonte (nesta ordem):**

1. Gire o cursor do potenciômetro até o extremo ligado ao COM.
2. Na E3631A, selecione **+25 V**, ajuste 15,00 V. Selecione **−25 V**, ajuste −15,00 V. Em cada uma, ajuste o limite de corrente para 0,05 A com a tecla **Display Limit**.
3. Ligue as saídas. Confira que o display indica **CV**.
4. Meça os pinos 7 e 4 em relação ao COM com o 34410A (**DC V**). Esperado: +15 V e −15 V.
5. Meça o pino 3 e gire o cursor devagar. Esperado: de 0 V até cerca de 1,15 V. **Não passe de 100 mA** no amperímetro.

![Tensão de referência no pino 3](img-bancada/fig1-cursor.png)

Sem fonte na porta não passa corrente de coletor, então o pino 6 fica alto (saturado). Isso é normal nesta etapa.

---

## Parte 3: ligar a saída de 6 V e calibrar a corrente

**Saída de +6 V da E3631A:** ajuste 3,00 V, limite de 0,11 A, saída desligada. A varredura vai só até 6 V; avise o professor e registre no relatório: "A varredura foi limitada a 6 V porque a bancada dispunha apenas da fonte E3631A, cujas saídas de ±25 V alimentavam o circuito de controle."

| Componente | Liga em | Outra ponta |
|---|---|---|
| Fonte E3631A, +6 V | entrada de corrente **I** do multímetro 34410A | |
| Multímetro 34410A, **LO** | ponto Porta (+) da protoboard | |
| Fonte E3631A, − (do +6 V) | trilho COM | |
| Osciloscópio DSO1002A, canal 1, fio vermelho | ponto Porta (+) da protoboard | fio preto no trilho COM |
| Osciloscópio DSO1002A, canal 2, fio vermelho | nó da tensão do sensor (emissor do BD139) | fio preto no trilho COM |

**Configurar o 34410A:** função corrente contínua (**Shift + DC V**). Confira que o display mostra A ou mA.

**Configurar o DSO1002A:** em cada canal, o menu **Ponta prova** deve ter o mesmo valor da chave da ponta (1X ou 10X). **Acoplamento: CC**. Canal 1: 1 V/div. Canal 2: 200 mV/div. Base de tempo: 1 ms/div. Desloque a linha de 0 V do canal 2 para baixo, perto da última divisão, para ver 1 V.

**Calibrar o primeiro ajuste (10 mA):**

1. Ligue a saída de +6 V ajustada em 3,00 V e confira que está em **CV**.
2. Gire o cursor do potenciômetro devagar até o amperímetro mostrar **10,0 mA**.
3. No canal 1 você vê uma linha em 3 V. No canal 2, a tensão do sensor fica em torno de 0,10 V. Anote onde o potenciômetro parou e a tensão do pino 3.

Ajustes seguintes: 50 mA (tensão do sensor em torno de 0,50 V) e 100 mA (em torno de 1,00 V). Para cada um, volte a 3,00 V e gire o potenciômetro.

![Tensão do sensor no osciloscópio](img-bancada/fig2-osciloscopio.png)

**Oscilação:** passe o canal 2 para **Acoplamento CA**, 10 mV/div. Esperado: linha praticamente reta. Se aparecer onda, aproxime os capacitores de filtro do LM741 e use fios curtos.

---

## Parte 4: varredura de tensão (corrente constante)

Para cada ajuste, **não mexa no potenciômetro** depois da calibração a 3,00 V. Mude só a tensão da saída de +6 V, de baixo para cima. Espere a leitura estabilizar em cada ponto. As ligações são as mesmas da Parte 3.

| Tensão na porta (canal 1) | I a 10 mA | I a 50 mA | I a 100 mA | Tensão do sensor (canal 2) |
|---:|---|---|---|---|
| 1,5 V | | | | |
| 2,0 V | | | | |
| 3,0 V (calibração) | 10,0 mA | 50,0 mA | 100,0 mA | |
| 4,0 V | | | | |
| 6,0 V | | | | |

Para cada coluna, calcule `100·(Imáx − Imín)/I(3 V)`. Esperado: menos de 5%. A simulação deu 0,06%.

![Corrente contra tensão](img-bancada/fig3-corrente-tensao.png)

**Cuidado com o calor:** a 6 V e 100 mA o BD139 dissipa cerca de 0,50 W (`P = (tensão da porta − tensão do sensor) × corrente`). Não toque no transistor. Sem dissipador, a 100 mA a temperatura interna pode chegar a cerca de 85 °C (estimativa com 35 °C no ambiente), perto do alvo de 90 °C do pré-projeto, que prevê dissipador. Faça o ponto de 6 V rápido, desligue e deixe esfriar antes da próxima série. Anote se a corrente deriva com o aquecimento.

**Se a fonte limitar durante a varredura:** ela sai de **CV**. Reduza a tensão ou aumente o limite (máximo de 110 mA).

---

## Parte 5: regulação de outra fonte (ensaio 2)

Fonte sob teste: saída de **+6 V** da E3631A, ajustada para 6,00 V, limite de 0,11 A, com o resistor da fonte de teste (10 Ω) em série.

| Componente | Liga em | Outra ponta |
|---|---|---|
| Fonte E3631A, +6 V | resistor da fonte de teste (10 Ω) | nó da tensão do terminal |
| Nó da tensão do terminal | entrada de corrente **I** do multímetro 34410A | |
| Multímetro 34410A, **LO** | ponto Porta (+) da protoboard | |
| Fonte E3631A, − (do +6 V) | trilho COM | |
| Osciloscópio DSO1002A, canal 1, fio vermelho | **nó da tensão do terminal** (depois do resistor da fonte de teste, antes do amperímetro) | fio preto no trilho COM |
| Osciloscópio DSO1002A, canal 2, fio vermelho | nó da tensão do sensor | fio preto no trilho COM |

Tire a ligação da Parte 3 antes de montar esta. Mantenha o canal 1 em **Acoplamento CC**, 1 V/div.

1. Cursor no extremo do COM (corrente zero). Leia a tensão do terminal no canal 1. Essa é a **tensão em vazio**, esperada em 6,00 V.
2. Gire o potenciômetro até cada corrente da tabela, lida no amperímetro. Anote a tensão do canal 1.

| Corrente (mA) | Tensão do terminal prevista | Tensão do terminal medida |
|---:|---:|---|
| 0 (vazio) | 6,00 V | |
| 10 | 5,90 V | |
| 25 | 5,75 V | |
| 50 | 5,50 V | |
| 75 | 5,25 V | |
| 100 | 5,00 V | |

3. Calcule a resistência de saída, `−ΔV/ΔI`, entre 10 e 100 mA. Esperado: **10 Ω**.
4. Calcule a regulação, `100 × (tensão em vazio − tensão com carga) / tensão com carga`, a 100 mA. Esperado: cerca de 20% (ideal).

![Regulação da fonte](img-bancada/fig4-regulacao.png)

Se a curva deixar de ser reta, confira se a fonte saiu do modo de tensão constante (**CV**) e se sobra tensão sobre o BD139.

---

## Parte 6: encerrar

1. Leve o cursor do potenciômetro até o extremo do COM.
2. Desligue as saídas da E3631A.
3. Anote para o relatório: valores reais dos resistores e dos capacitores, tensão do pino 3 em cada ajuste e se a corrente derivou com o calor.

## Se algo der errado

| Sintoma | Causa provável |
|---|---|
| Corrente fica em zero com o cursor no meio | Pino 3 sem tensão (potenciômetro ou resistor do divisor mal ligados), BD139 com pinos trocados, ou 34410A em modo de tensão |
| Corrente cai em 1,5 V | Falta tensão entre coletor e emissor. Suba a tensão da porta |
| Tensão do sensor oscila | Aproxime os capacitores de filtro do LM741 e encurte os fios |
| A saída de +6 V sai de CV | Passou do limite de corrente. Reduza a tensão ou o ajuste |
| BD139 muito quente | Reduza o tempo a 6 V e deixe esfriar entre as séries |
