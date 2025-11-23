# Bag of Words é uma forma simples de representar textos numericamente
# assim, vc ignora a ordem das palavras e foca somente em quantas vezes a palavra aparece

''' 
funciona assim: 
1) você cria um vocabulário com todas as palavras únicas
2) você cria um vetor onde cada posição representa quantas vezes aquela palavra apareceu no texto

ex:
"O Gato marrom"
"O cachorro perdido"

Como vocabulário, temos ["O", "Gato", "marrom", "cachorro", "perdido"] => note que o segundo "o" sumiu, pois não é mais único
Como vetor, temos:
[1 1 1 0 0] => "O Gato marrom"; como não apareceu "cachorro" nem "perdido", os dois últimos estão zerados
[1 0 0 1 1] => "O cachorro perdido"; apareceu "o", então o primeiro tá com 1. Não apareceu "Gato" ou "Marrom", então o 2° e 3° estão zerados
'''

# para usar bag of words no Python, o scikit-learn tem o CountVectorizer, que já faz o trabalho

from sklearn.feature_extraction.text import CountVectorizer

# agora vamos criar um conjunto de texto:
documentos = [
    "O Gato preto pulou no rio",
    "O cachorro marrom latiu para o cachorro",
    "O pássaro azul voou sobre o muro",
    "O gato, cachorro e pássaro brigaram"
]

# criamos o vetor:
vetor = CountVectorizer(lowercase=True, stop_words=None) 

# aprender o vocabulário e transformar pra números ao mesmo tempo:
matriz = vetor.fit_transform(documentos)

# printar o vocabulário
# note que, por padrão, o CountVectorizer ignora palavras com menos de dois dígitos
# então o "O" e o "e" são ignorados
print("Vocabulário:", vetor.get_feature_names_out())

# converter a matriz para array e printar
print("\n Matriz Bag of Words:\n", matriz.toarray())

# coisa doida né?!

# agora vamos falar de TF-IDF
'''
TF-IDF serve para classificar as palavras de um documento/matriz por peso.

Vamos assumir que eu tenho um documento, que é uma matriz onde cada linha é uma frase.
O documento é:
[   "cachorro cachorro cachorro",
    "gato gato cachorro",
    "cachorro gato" ]

TF => Calcula a proporção de cada palavra em relação àquela frase/linha.
    Por exemplo, na linha 0, temos "cachorro cachorro cachorro" => TF cachorro = 3/3 = 1; TF gato = 0/3 = 0
    Na linha 1, temos "gato gato cachorro" => TF cachorro = 1/3 = 0,333; TF gato = 2/3 = 0,667
    Na linha 2, temos "cachorro gato" => TF cachorro = 1/2 = 0,5; TF gato = 1/2 = 0,5

IDF => Calcula o peso da palavra com base em quantas vezes ela apareceu no documento inteiro.
    Note que, quanto mais vezes a palavra aparecer, menos única ela é — e, por isso, menor seu peso.
    Por exemplo, cachorro aparece 5 vezes no nosso documento.
    Então, o peso dele será menor que o peso do gato, que aparece somente 3 vezes.

Multiplicamos o TF x IDF e chegamos no peso da palavra, que será mostrado para nós abaixo.
'''

# vamos fazer um exemplo

# importamos o TfidfVectorizer
from sklearn.feature_extraction.text import TfidfVectorizer

# vamos escolher um documento parecido com aquele ali em cima
documentos1 = [
    "cachorro cachorro cachorro",
    "gato gato cachorro",
    "cachorro gato",
    "cachorro cachorro gato",
    "gato gato gato"
]

# aqui temos o vetor
vetor1 = TfidfVectorizer()

# transforma em matriz
matriz1 = vetor1.fit_transform(documentos1)

# printa
print("Vocabulário:", vetor1.get_feature_names_out())
print("\n Matriz TF-IDF:\n", matriz1.toarray())

# por via de curiosidade, vamos transformar o texto do bag of words para TF-IDF também
vetor2 = TfidfVectorizer()
matriz2 = vetor2.fit_transform(documentos)
print("Vocabulário:", vetor2.get_feature_names_out())
print("\n Matriz TF-IDF:\n", matriz2.toarray())
# ficou bem mais ilegível pela quantidade de palavras, haha!

# doideira