# Relatório

> [!CAUTION]
>
> - Você <ins>**não**</ins> **pode utilizar ferramentas de IA para escrever este relatório**.

## Identificação

- **Nome**: Alexandre Ikeda Mucenic
- **Cartão UFRGS:** 587903


## Dados utilizados

1. **Dataset 1**: <https://terrabrasilis.dpi.inpe.br/queimadas/bdqueimadas/#exportar-dados>
    * **Descrição curta**: Detecções de focos de fogo (queimadas) por satélite. O site permite filtrar os dados para um subconjunto desejado. Os dados utilizados para esse trabalho são da América do Sul, detectados pelo satélite NOAA-20, no período entre 24/12 e 25/12 de 2025. Os demais filtros não foram utilizados. Dados com valores faltantes (-999 no csv) foram ignorados para a visualização.


## Código-fonte da visualização

- **Arquivo principal**: [plot_natal.py](natal2025-queimadas/plot_natal.py)
- **Arquivos complementares (se houver)**: 
    - [environment.yml](environment.yml) : dependências de `plot_natal.py`
    - [plot_natal.ipynb](natal2025-queimadas/plot_natal.ipynb) : versão do `plot_natal.py` compatível com Google Colab (o colab pede um upload do csv quando for rodado)
    - [focos_AmericaDoSul_NOAA-20_2025-12-24_2025-12-25.csv](natal2025-queimadas/focos_AmericaDoSul_NOAA-20_2025-12-24_2025-12-25.csv) : arquivo csv com os dados


## Imagem da visualização gerada

![Visualização resultante](natal2025-queimadas/vis-natal.png)


## Descrição da visualização

### Legenda (*caption*)

Visualização (a): cada ponto corresponde a um foco (detecção do satélite), e são coloridos em relação à sua classe de risco (padrão do INPE). A linha do Equador aparece tracejada.

Visualização (b): cada barra corresponde a um bioma brasileiro ou um país (que não seja o Brasil). Todas as barras somam 100%, com cada segmento representando a proporção de pontos pertencentes a cada classe de risco em cada região, e são ordenadas, de cima para baixo, pela porcentagem de pontos azuis (risco mínimo + baixo). O número à esquerda de cada barra indica a porcentagem de focos com risco mínimo ou baixo (azuis), e o valor entre parênteses ao lado de cada barra é o número de focos detectados na região. Regiões com menos de 40 focos não aparecem nessa visualização (são ignoradas).

O risco de fogo (valor usado para coloração) é um índice calculado pelo INPE a partir de dias sem chuva, precipitação e vegetação. As 5 classes de risco são os intervalos padrão do INPE (valores de 0 a 1):
- Mínimo: até 0,15
- Baixo: acima de 0,15 até 0,4
- Médio: acima de 0,4 até 0,7
- Alto: acima de 0,7 até 0,95
- Crítico: acima de 0,95 até 1


### Conclusão demonstrada pela visualização

57% dos focos ocorreram ao norte do Equador. 1% dos focos na Venezuela tinham risco mínimo ou baixo, enquanto que no Cerrado brasileiro 88% tinham risco mínimo ou baixo.

Ao norte do Equador é esperado o surgimento do fogo, como indicado pelo índice de risco do INPE. No entanto, no Brasil, na Amazônia e no Cerrado, a grande maioria dos focos aparecem onde o índice indicaria um pequeno risco de surgimento de fogo. Na Mata Atlântica, a porcentagem é de 50%, que ainda é um número elevado quando comparado às demais regiões. Somente a Caatinga apresenta uma porcentagem menor (33%) entre os biomas brasileiros.

Esperava-se que a grande maioria dos focos apresentasse alto risco de fogo, mas aparecem também focos de baixo risco em grandes quantidades.

Hipótese: As observações de fogo no Brasil, quando comparadas ao norte do Equador, sugerem que a maioria do fogo no Brasil é de origem humana (por exemplo, por causa do manejo agrícola e da limpeza de pasto).

As observações de fogo com baixo risco não são exclusivas ao Cerrado e Amazônia, mas é onde são mais predominantes.

#### Limitações da Visualização

As detecções são de apenas dois dias: o feriado de Natal de 2025.

O risco de fogo (RiscoFogo no csv) é um modelo. Se estiver mal calibrado, a conclusão poderia ter sido diferente.

O satélite NOAA-20 passa duas vezes ao dia, então o mesmo fogo pode ter sido contado duas vezes (mas isso não deve afetar significativamente as proporções).