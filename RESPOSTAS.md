# Respostas — Reflexão sobre os paradigmas

**Nome:**
**Matrícula:**

## 1. Orientação a objetos
Quais foram as vantagens e as dificuldades de resolver o problema com classes (semanas 1 e 2)?
**R=**
Vantagens: o código fica organizado, porque cada tipo de produto tem sua própria classe com sua alíquota. Também é fácil acrescentar novas categorias, é só criar outra subclasse. E a regra de que o preço não pode ser negativo fica dentro da classe Produto, valendo para todos os produtos.

Dificuldades: o código ficou mais longo, com várias classes e métodos especiais. O carrinho muda a todo momento (adicionar e remover), o que facilita cometer erros. Por fim, foi preciso cuidar do arredondamento, que é feito por unidade antes de multiplicar pela quantidade.

## 2. Programação funcional
Quais foram as vantagens e as dificuldades de resolver o problema com funções puras, sem classes e sem laços (semanas 3 e 4)?
**R=**
Vantagens: as funções são fáceis de testar, porque o mesmo valor de entrada sempre dá o mesmo resultado e nada muda fora delas. Os dados (Item) não são alterados, então há menos risco de erro escondido. Além disso, dá para combinar funções, como em compor, e criar variações, como a criar_calculadora com outra alíquota.

Dificuldades: foi preciso pensar sem for e sem class, usando map, filter, sorted e lambda, o que parece estranho no início. Conceitos como closure e compor (aplicar da direita para a esquerda

## 3. Comparação
Se o governo criasse uma nova categoria de produto (por exemplo, "redução de 30%"), o que você precisaria mudar em cada versão? Qual delas seria mais fácil de alterar? Por quê?
**R=**
Versão com classes: crio uma nova subclasse, por exemplo ProdutoReducao30, com aliquota() retornando 70% da alíquota padrão (0,175). Não preciso mexer em Produto nem em Carrinho, porque o carrinho chama imposto() sem saber o tipo do produto.

Versão funcional: preciso fazer duas mudanças. Adiciono "reducao_30": 0.175 no dicionário ALIQUOTAS. Também adiciono a categoria no dicionário interno de criar_calculadora, com 70% da alíquota padrão recebida. O gerar_relatorio já usa ALIQUOTAS, então a nova categoria aparece nele sozinha.

Qual é mais fácil: as duas são simples, mas eu diria que a versão com classes é um pouco mais fácil e segura. A mudança fica em um só lugar e não altera nenhum código que já funciona. Na versão funcional, a alíquota aparece em dois lugares, e esquecer um deles gera um erro difícil de perceber. Em compensação, adicionar uma linha em um dicionário é mais curto do que escrever uma classe.

## 4. Alíquota zero
Explique, com suas palavras, por que um produto da cesta básica ainda executa o método `imposto()` em vez de "pular" o cálculo.
**R=**
Porque, na lei, a cesta básica tem alíquota zero, e isso não é o mesmo que isenção. Com alíquota zero, o imposto continua existindo e é calculado, só que o resultado é R$ 0,00 (preço × 0% = 0). Na isenção, a operação sairia da cobrança e o cálculo nem aconteceria.

Essa diferença importa porque, com alíquota zero, as empresas mantêm o crédito do imposto pago nas etapas anteriores, e o benefício chega melhor ao consumidor. O código imita isso: o produto da cesta básica executa imposto() como todos os outros, e o método devolve 0.0 porque a alíquota dele é zero.

Isso também é um exemplo de polimorfismo. Todos os produtos respondem ao mesmo método, e cada um aplica a sua regra. Assim o carrinho não precisa de nenhum if para tratar a cesta básica de forma especial. Ele chama imposto() em todos, e o produto da cesta básica devolve zero.
