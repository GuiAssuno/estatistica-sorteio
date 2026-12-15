# Coletar o maximo de dados possiveis do evento.
Como estou usando sorteios como um evento totalmente aleatorio e impossivel de prever para fazer minhas analise, vou focar em dados que posso obter de um sorteio.

### Sorteio: Mega-Sena
Dados constantes:
- Numeros: $60 \text{ (01 até 60)}$.
- Escolhas: $6$ numeros, a ordem não importa e não repete.
- Combinações: Combinação simples $C_{n,p} = \dfrac{n!}{p!(n−p)!}$
    - Onde $n = 60$  e  $p = 6$
    - Trocando a Formula: $C_{n,p} = \dfrac{60!}{6!(60−6)!} = 50.063.860$ combinações
- Chance de acerto: $0.0000019974488583181560510915458776051\%$

Dados Acumulativos:
- Quantidade de sorteios já realizados.
- Sequencias que já sairam.

Dados "Irrelevantes":
- Data do sorteio. 
- Clima.
- Horario.
- Quantidade de ganhadores. 
- Cidade dos ganhadores. 
- Valor do sorteio.
