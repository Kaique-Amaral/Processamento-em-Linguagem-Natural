# vamos fazer a mesma coisa que o projeto 1, mas vamos criar os nossos próprios textos e rótulos
# faremos em português, também
import nltk

textos = [
    "O cheiro daqui é desagradável.",
    "Você é muito especial para mim.",
    "Não gosto de café sem açúcar.",
    "Essa música é irritante.",
    "Essa música me dá paz.",
    "Ele é muito rude.",
    "Amo viajar e conhecer lugares novos.",
    "O filme foi decepcionante.",
    "Você foi muito insensível comigo.",
    "Essa sobremesa está maravilhosa.",
    "Não gostei da sua atitude.",
    "Gosto de como ele é educado.",
    "Esse café está horrível.",
    "Esse café está perfeito.",
    "Hoje o clima está insuportável.",
    "Hoje o clima está perfeito.",
    "Não gosto de multidões.",
    "Essa cidade é muito barulhenta.",
    "Você canta muito bem.",
    "Você canta muito mal.",
    "Adoro o som do mar.",
    "Essa conversa está sendo muito agradável.",
    "O som do trânsito me irrita.",
    "Essa conversa está chata.",
    "Me diverti muito no passeio.",
    "O passeio foi bem entediante.",
    "A paisagem daqui é deslumbrante.",
    "Você tem ideias muito criativas.",
    "A paisagem não é tão bonita quanto esperava.",
    "Ele faz o trabalho de qualquer jeito.",
    "Ele é muito bom no que faz.",
    "Ele é preguiçoso.",
    "Você é muito inteligente.",
    "Não estou animado para amanhã.",
    "Estou muito animado para amanhã.",
    "Essa música me deixa nervoso.",
    "Essa música me deixa muito feliz.",
    "Odeio despedidas.",
    "Amo abraços apertados.",
    "É ruim ver as pessoas que amo tristes.",
    "Esse lugar é desconfortável.",
    "Esse lugar é mágico.",
    "É bom ver as pessoas que amo felizes.",
    "Não gosto de como você me trata.",
    "Hoje foi improdutivo.",
    "Gosto de como você me entende.",
    "Hoje foi um dia produtivo.",
    "Detesto quando falam alto perto de mim.",
    "Essa comida tem um sabor incrível.",
    "Gosto do jeito que ela sorri.",
    "Essa comida está sem tempero.",
    "Ela é muito antipática.",
    "Gosto de como ela é simpática.",
    "Essa série é muito ruim.",
    "Não gosto de dias muito quentes.",
    "Essa série é muito divertida.",
    "Adoro quando chove e eu posso ficar em casa.",
    "Achei essa roupa feia.",
    "A cor dessa roupa ficou perfeita em você.",
    "Estou entediado.",
    "Você me inspira a ser melhor.",
    "Fiquei muito feliz com o presente.",
    "Não gostei do presente.",
    "Seu comentário foi desagradável.",
    "Esse prato está sem graça.",
    "Seu sorriso é contagiante.",
    "A comida de hoje estava deliciosa.",
    "Ele sempre me faz sorrir.",
    "Não gostei da comida de hoje.",
    "Adorei a surpresa que você preparou.",
    "Ele sempre reclama de tudo.",
    "Não suporto filas longas.",
    "Você é uma ótima companhia.",
    "O serviço do restaurante foi ruim.",
    "Não gosto de ficar esperando.",
    "Amo a sensação de realizar algo importante.",
    "Você faz um ótimo trabalho.",
    "Acho o pôr do sol tão bonito.",
    "Você demorou demais para responder.",
    "Acho esse filme muito chato.",
    "Ele é uma pessoa muito gentil.",
    "Eu gosto muito de chocolate quente.",
    "Ele é uma pessoa muito arrogante.",
    "Ele é muito desorganizado.",
    "Essa música me deixa triste.",
    "É tão bom passar tempo com minha família.",
    "Hoje acordei cansado e sem ânimo.",
    "Hoje acordei me sentindo ótimo.",
    "Ele é muito talentoso.",
    "Adoro passar tempo com meus amigos.",
    "O clima está péssimo hoje.",
    "Esse foi um dos piores dias da minha vida.",
    "Foi um dos melhores dias da minha vida.",
    "Não gostei da sua escolha.",
    "Gosto muito do seu estilo.",
    "O filme foi incrível do começo ao fim.",
    "Não gosto de viajar de ônibus.",
    "Essa música é irritante.",
    "Esse café está horrível.",
    "Amo ouvir música calma à noite.",
    "A vista daqui é de tirar o fôlego.",
    "Eu não gosto de ameixas.",
    "Não gosto de crianças.",
    "Você não gostou do que eu fiz ontem, né?",
    "Por favor, pare.",
    "Não gostei disso.",
    "Gosto bastante daquilo.",
    "Não amo você mais.",
    "Simplesmente não era para ser.",
    "Não gosto de chocolate pois ele é amargo",
    "Não gosto de quando você faz isso",
    "Não gostaria que fizesse isso",
    "Ele gosta de ficar triste",
    "Ele adora ficar triste",
    "Eu gosto de não gostar de você",
    "Eu sou gay",
    "Ele é gay",
    "Ele não é gay",
    "Eu não sou gay"
]

rotulos = [
    "N",  # "O cheiro daqui é desagradável."
    "P",  # "Você é muito especial para mim."
    "N",  # "Não gosto de café sem açúcar."
    "N",  # "Essa música é irritante."
    "P",  # "Essa música me dá paz."
    "N",  # "Ele é muito rude."
    "P",  # "Amo viajar e conhecer lugares novos."
    "N",  # "O filme foi decepcionante."
    "N",  # "Você foi muito insensível comigo."
    "P",  # "Essa sobremesa está maravilhosa."
    "N",  # "Não gostei da sua atitude."
    "P",  # "Gosto de como ele é educado."
    "N",  # "Esse café está horrível."
    "P",  # "Esse café está perfeito."
    "N",  # "Hoje o clima está insuportável."
    "P",  # "Hoje o clima está perfeito."
    "N",  # "Não gosto de multidões."
    "N",  # "Essa cidade é muito barulhenta."
    "P",  # "Você canta muito bem."
    "N",  # "Você canta muito mal."
    "P",  # "Adoro o som do mar."
    "P",  # "Essa conversa está sendo muito agradável."
    "N",  # "O som do trânsito me irrita."
    "N",  # "Essa conversa está chata."
    "P",  # "Me diverti muito no passeio."
    "N",  # "O passeio foi bem entediante."
    "P",  # "A paisagem daqui é deslumbrante."
    "P",  # "Você tem ideias muito criativas."
    "N",  # "A paisagem não é tão bonita quanto esperava."
    "N",  # "Ele faz o trabalho de qualquer jeito."
    "P",  # "Ele é muito bom no que faz."
    "N",  # "Ele é preguiçoso."
    "P",  # "Você é muito inteligente."
    "N",  # "Não estou animado para amanhã."
    "P",  # "Estou muito animado para amanhã."
    "N",  # "Essa música me deixa nervoso."
    "P",  # "Essa música me deixa muito feliz."
    "N",  # "Odeio despedidas."
    "P",  # "Amo abraços apertados."
    "N",  # "É ruim ver as pessoas que amo tristes."
    "N",  # "Esse lugar é desconfortável."
    "P",  # "Esse lugar é mágico."
    "P",  # "É bom ver as pessoas que amo felizes."
    "N",  # "Não gosto de como você me trata."
    "N",  # "Hoje foi improdutivo."
    "P",  # "Gosto de como você me entende."
    "P",  # "Hoje foi um dia produtivo."
    "N",  # "Detesto quando falam alto perto de mim."
    "P",  # "Essa comida tem um sabor incrível."
    "P",  # "Gosto do jeito que ela sorri."
    "N",  # "Essa comida está sem tempero."
    "N",  # "Ela é muito antipática."
    "P",  # "Gosto de como ela é simpática."
    "N",  # "Essa série é muito ruim."
    "N",  # "Não gosto de dias muito quentes."
    "P",  # "Essa série é muito divertida."
    "P",  # "Adoro quando chove e eu posso ficar em casa."
    "N",  # "Achei essa roupa feia."
    "P",  # "A cor dessa roupa ficou perfeita em você."
    "N",  # "Estou entediado."
    "P",  # "Você me inspira a ser melhor."
    "P",  # "Fiquei muito feliz com o presente."
    "N",  # "Não gostei do presente."
    "N",  # "Seu comentário foi desagradável."
    "N",  # "Esse prato está sem graça."
    "P",  # "Seu sorriso é contagiante."
    "P",  # "A comida de hoje estava deliciosa."
    "P",  # "Ele sempre me faz sorrir."
    "N",  # "Não gostei da comida de hoje."
    "P",  # "Adorei a surpresa que você preparou."
    "N",  # "Ele sempre reclama de tudo."
    "N",  # "Não suporto filas longas."
    "P",  # "Você é uma ótima companhia."
    "N",  # "O serviço do restaurante foi ruim."
    "N",  # "Não gosto de ficar esperando."
    "P",  # "Amo a sensação de realizar algo importante."
    "P",  # "Você faz um ótimo trabalho."
    "P",  # "Acho o pôr do sol tão bonito."
    "N",  # "Você demorou demais para responder."
    "N",  # "Acho esse filme muito chato."
    "P",  # "Ele é uma pessoa muito gentil."
    "P",  # "Eu gosto muito de chocolate quente."
    "N",  # "Ele é uma pessoa muito arrogante."
    "N",  # "Ele é muito desorganizado."
    "N",  # "Essa música me deixa triste."
    "P",  # "É tão bom passar tempo com minha família."
    "N",  # "Hoje acordei cansado e sem ânimo."
    "P",  # "Hoje acordei me sentindo ótimo."
    "P",  # "Ele é muito talentoso."
    "P",  # "Adoro passar tempo com meus amigos."
    "N",  # "O clima está péssimo hoje."
    "N",  # "Esse foi um dos piores dias da minha vida."
    "P",  # "Foi um dos melhores dias da minha vida."
    "N",  # "Não gostei da sua escolha."
    "P",  # "Gosto muito do seu estilo."
    "P",  # "O filme foi incrível do começo ao fim."
    "N",  # "Não gosto de viajar de ônibus."
    "N",  # "Essa música é irritante."
    "N",  # "Esse café está horrível."
    "P",  # "Amo ouvir música calma à noite."
    "P",   # "A vista daqui é de tirar o fôlego."
    "N",
    "N",
    "N",
    "N",
    "N",
    "P",
    "N",
    "N",
    "N",
    "N",
    "N",
    "P",
    "P",
    "P",
    "P",
    "P",
    "N",
    "N"
]


# vamos lematizar as palavras, pq português é mt complexo (mais que o inglês)
import spacy
nlp = spacy.load("pt_core_news_sm")


def lematizar_textos(lista_de_textos):
    resultados = []
    for texto in lista_de_textos:
        doc = nlp(texto)
        lemmas = " ".join([token.lemma_ for token in doc if not token.is_stop])
        resultados.append(lemmas)
    return resultados

stopwords_pt = list(nlp.Defaults.stop_words)

textos_lematizados = lematizar_textos(textos)

from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(
    textos_lematizados, rotulos, test_size=0.2, random_state=42, stratify=rotulos
)

from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

pipeline = make_pipeline(
    TfidfVectorizer(
        max_features=5000,  # vamos limitar o vocabulário a 5000 só pra acelerar os treinos. podemos alterar depois
        stop_words=stopwords_pt,    # remove as stopwords em ptbr
        ngram_range=(1,2),   # Unigrams = uma palavra por vez. Ex: "Eu adoro abacaxi" = ["eu", "adoro", "abacaxis"]. Bigrams = duas palavras por vez. "Eu adoro abacaxi" = ["eu adoro", "adoro abacaxis"]
        lowercase=True # padroniza para minúsculas
    ),
    LogisticRegression(max_iter=2000) # mais interações pra evitar warning de não convergir
)

pipeline.fit(x_train, y_train) 

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

y_pred = pipeline.predict(x_test)

print("Precisão:", accuracy_score(y_test, y_pred))
print()
print(classification_report(y_test, y_pred))
print()
print("Matriz de Confusão:", confusion_matrix(y_test, y_pred))

'''"Eu gosto bastante de você",
    "Ficar com você é o que eu mais gosto de fazer no meu dia a dia",
    "Odeio dias chuvosos",
    "Adoro comer doces",
    "Amo dar a bunda para vários homens",
    "Eu te amo, Erica.",
    "Você demora para entender né?",
    "Tenho fome",
    "Estou com saudades",
    "Não gosto de pepino",
    "Esse lugar é desconfortável.",
    "Chocolate às vezes amarga",
    "Meus pais morreram.",
    "Meus pais morreram o que me deixou muito triste.",
    "Odeio dias chuvosos",
    "Não gosto de pepino e às vezes eu odeio dias chuvosos e meus pais morreram o que me deixou muito triste.",
    "Pepino",
    "Esse é o Kaique",
    "O Alfredo adore ficar triste às vezes",
    "Eu sou gay",
    "Eu não sou gay",
    "Legalmente errado, moralmente questionável, pessoalmente eu gosto."'''

novasfrases = [
]


while 1:
    novafrase = input("Escreva uma frase: ")
    novasfrases.append(novafrase)
    predicao = pipeline.predict(novasfrases)
    for texto, rotulo in zip(novasfrases, predicao):
        print(f"> {texto}\nPredição: {rotulo}\n")