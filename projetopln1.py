
# nesse projeto, pegaremos opiniões de filmes escritas por pessoas
# e vamos tentar descobrir automaticamente se a review é positiva(pos) ou negativa(neg)
import nltk
from nltk.corpus import movie_reviews

# baixar o corpus
nltk.download("movie_reviews")

# criar lista de textos (textos) e rótulos (labels)
# para cada fileid na lista movie_reviews.fileids, devolve as palavras daquele review e junta as palavras com espaço, virando um único texto por review
textos = ["".join(movie_reviews.words(fileid)) for fileid in movie_reviews.fileids()]

# para cada fileid na lista movie_reviews.fileids, pega a categoria daquela fileid. Ou seja, rotula com pos ou neg
rotulo = [movie_reviews.categories(fileid)[0] for fileid in movie_reviews.fileids()]

# em aprendizado de máquina supervisionado, rótulos são as respostas corretas que o modelo vai aprender a prever
# no nosso exemplo, cada texto vai vir já com um rótulo, falando se a opinião é negativa ou positiva (neg ou pos)
# e vamos tentar fazer o modelo passar a ver só o texto e tentar prever se a opinião é negativa ou positiva

# para podermos dividir entre treino e teste real para o nosso modelo:
from sklearn.model_selection import train_test_split

# vamos separar 95% treino e 5% teste, mantendo a mesma proporção de reviews negativos e positivos
# pode alterar quanto quiser
x_train, x_test, y_train, y_test = train_test_split(
    textos, rotulo, test_size=0.2, random_state=42, stratify=rotulo
)

# agora vamos criar uma pipeline, uma lista de tarefas que serão aplicadas em ordem
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer # transforma textos em matrizes, igual anteriormente fizemos
from sklearn.linear_model import LogisticRegression

# a pipeline vai ser: texto cru => avaliar com TF-IDF => classificar em pos ou neg
pipeline = make_pipeline(
    TfidfVectorizer(
        max_features=5000,  # vamos limitar o vocabulário a 2000 só pra acelerar os treinos. podemos alterar depois
        stop_words="english",    # remove as stopwords em inglês, pq o corpus é inglês
        ngram_range=(1,2),   # Unigrams = uma palavra por vez. Ex: "Eu adoro abacaxi" = ["eu", "adoro", "abacaxis"]. Bigrams = duas palavras por vez. "Eu adoro abacaxi" = ["eu adoro", "adoro abacaxis"]
        lowercase=True # padroniza para minúsculas
    ),
    LogisticRegression(max_iter=2000) # mais interações pra evitar warning de não convergir
)

# agora pra treinar:
pipeline.fit(x_train, y_train) 
# isso serve pra ajustar as duas etapas do pipeline ali em cima
# TfidVectorizer = cria um vocabulário até o limite max_features (2000), calcula o IDF de cada palavra e converte em TF-IDF
# depois, vai pra segunda etapa
# LogisticRegression = recebe a matriz de números, vai inicializar pesos aleatórios para cada palavra e vai ir ajustando para separar os pesos negativos dos positivos
# e vai guardar esses pesos e parâmetros para uso futuro 

# por fim, avaliar:
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

y_pred = pipeline.predict(x_test)   # a pipeline chama o TfidVectorizer pra vetorizar x_test com o vocabulário do treino, e depois tenta predizer os rótulos

# métricas:
print("Precisão:", accuracy_score(y_test, y_pred))
print()
print(classification_report(y_test, y_pred))
# precision (precisão): entre todas as previsões dessa classe, quantas estavam certas.
# recall (revocação ou sensibilidade): entre todos os exemplos reais dessa classe, quantos foram detectados corretamente.
# f1-score: média harmônica entre precisão e recall — bom para comparar modelos quando há desequilíbrio de classes.
# support: número de exemplos reais dessa classe no conjunto de teste.
# accuracy: precisão geral
# macro avg: média simples das métricas entre classes (trata todas as classes igualmente).
# weighted avg: média ponderada pelo número de exemplos de cada classe

print()
print("Matriz de Confusão:", confusion_matrix(y_test, y_pred)) # sobre o quantos positivos ele colocou como negativos
# linha 1: negativos previstos corretamente como negativos, negativos previstos como positivos (false positives)
# linha 2: positivos previstos como negativos(false negatives), positivos previstos corretamente como positivos

# vamos criar umas frases minhas também, só pra ver se ele consegue classificar direitinho
novasfrases = [
    "I really loved this movie, it was amazing and touching",
    "Terrible plot and awful writing!",
    "This was, strangely, the best mobie I've ever seen. 10/10"
]

predicao = pipeline.predict(novasfrases)
for texto, rotulo in zip(novasfrases, predicao):
    print(f"> {texto}\nPredição: {rotulo}\n")
    
# por curisoidade (extra), vamos comparar com o NaveBayes, outra ferramenta como a Regressão Logística que usamos acima:

from sklearn.naive_bayes import MultinomialNB
novapipeline = make_pipeline(
    TfidfVectorizer(
        max_features=5000,
        stop_words="english",
        ngram_range=(1,2),
        lowercase=True
    ),
    MultinomialNB()
)

novapipeline.fit(x_train, y_train)

predicao2 = novapipeline.predict(novasfrases)

print("Acurácia NB:", accuracy_score(y_test, novapipeline.predict(x_test)))

for texto, rotulo in zip(novasfrases, predicao2):
    print(f">{texto}\nPredição: {rotulo}\n")
    


novasfrases = [
]


while 1:
    novafrase = input("Escreva uma frase: ")
    novasfrases.append(novafrase)
    predicao = novapipeline.predict(novasfrases)
    for texto, rotulo in zip(novasfrases, predicao):
        print(f"> {texto}\nPredição: {rotulo}\n")

# Precisão Regressão Logística: 71%
# Precisão Naive Bayes: 73%
