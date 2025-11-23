import nltk
from nltk.stem.snowball import SnowballStemmer

texto = SnowballStemmer.languages #listar as linguagens que ele suporta
print(texto)

snowballstemmer =  SnowballStemmer('portuguese') # criando um objeto stemizador, ou seja, que readicaliza/simplifica as palavras
print(snowballstemmer.stem('Computação'))
print(snowballstemmer.stem('Computador'))
print(snowballstemmer.stem('Computando'))
#vai printar "comput" para todas!

# agora pra lematizar as palavras, outra forma de simplificação
from nltk.stem import WordNetLemmatizer

nltk.download('wordnet')

wordnetlemmatizer = WordNetLemmatizer()
print(wordnetlemmatizer.lemmatize('rocks'))
print(wordnetlemmatizer.lemmatize('corpora'))
print(wordnetlemmatizer.lemmatize('computer'))

''' também dá pra informar a função sintática da palavra no parâmetro 'pos'. Por exemplo, vou usar um "a" a seguir
"a" significa "adjetivo" nesse caso'''

print(wordnetlemmatizer.lemmatize("better", pos ="a"))
print(wordnetlemmatizer.lemmatize("worse", pos="a"))
print(wordnetlemmatizer.lemmatize("bigger", pos="a"))

''' o uso da função sintática pode alterar ou melhorar o resultado da lematização'''
print(wordnetlemmatizer.lemmatize("clustering"))
print(wordnetlemmatizer.lemmatize("clustering", pos="v")) # "v" = "verbo"