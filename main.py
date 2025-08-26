from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def main():
    information = """
        Elon Reeve Musk FRS (Pretòria, 28 de juny de 1971) és un empresari, inversor i magnat conegut pels seus papers clau a l'empresa espacial SpaceX i l'automobilística Tesla, Inc. També és conegut per ser propietari de X Corp. (que opera la plataforma X, abans Twitter), i pel seu paper a la fundació de xAI, Neuralink i OpenAI. Segons Forbes, a desembre de 2024, Musk és la persona més rica del món; amb un patrimoni net estimat de 430.000 milions de dòlars.[1] El 2021 va ser proclamat "persona més influent de l'any" per la revista Time. Actualment, des de gener de 2025, exerceix com a administrador del Departament d'Eficiència Governamental de la Casa Blanca en el segon govern de Donald Trump.[2]

Entre els seus càrrecs executius més destacats hi figuren els següents:

Fundador, director executiu, director tecnològic i dissenyador en cap d'SpaceX;
Inversor àngel, director general i arquitecte de productes de Tesla, Inc.;
Fundador de The Boring Company;
Cofundador de Neuralink
Cofundador d'OpenAI;
Executiu en cap de Twitter.
Musk es va convertir el 2022 en el primer multimilionari en perdre més de 200.000 milions de dòlars, després d'haver estat dos anys abans el primer que els havia superat. Amb la caiguda de la seva fortuna fins a 140.000 milions de dòlars des dels 340.000 milions, aquest any el va acabar perdent la posició de persona més rica del món. El motiu principal fou sobretot la caiguda del valor de Tesla en un 68% durant l'any.[3]

Les accions i les opinions expressades per Musk l'han convertit en una figura polaritzadora. Se l'ha criticat per fer declaracions poc científiques i enganyoses, inclosa la desinformació sobre la COVID-19,[4] afirmar comentaris antisemites i transfòbics i promoure teories conspiratives.[5] La seva gestió de Twitter ha estat controvertida pels grans acomiadaments d'empleats, l'augment de publicacions amb incitació a l'odi, la desinformació[6] i els canvis a les característiques del servei, inclosa la verificació.

A principis de 2024, Musk va començar a participar activament en la política nord-americana com a partidari polític i financer del candidat a la presidència dels EUA Donald Trump, convertint-se en el donant polític més important de les eleccions del 2024. Després de guanyar al novembre, Trump va anunciar que havia triat Musk per codirigir la junta assessora del nou Departament d'Eficiència Governamental (DOGE).[7]

Biografia
Musk va néixer de mare canadenca i pare sudafricà i es va criar a Pretòria (Sud-àfrica). Va estudiar breument a la Universitat de Pretòria abans de traslladar-se al Canadà als 17 anys. Es va matricular a la Queen's University i es va traslladar a la Universitat de Pennsilvània dos anys després, on es va llicenciar en economia i física. El 1995 es va traslladar a Califòrnia per assistir a la Universitat Stanford, però en lloc d'això va començar la seva carrera com a empresari, cofundant l'empresa de programari web Zip2 amb el seu germà Kimbal. L'empresa va ser adquirida per Compaq per 307 milions de dòlars el 1999. Aquest mateix any, Musk va cofundar el banc en línia X.com, que es va fusionar amb Confinity el 2000 per formar PayPal. L'empresa va ser comprada per eBay el 2002 per 1.500 milions de dòlars.

El 2002, Musk va fundar SpaceX, un fabricant aeroespacial i empresa de serveis de transport espacial, de la qual és conseller delegat i enginyer en cap. El 2004, es va unir al fabricant de vehicles elèctrics Tesla Motors, Inc. (ara Tesla, Inc.) com a president i arquitecte de productes, convertint-se en el seu executiu en cap el 2008. El 2006, va ajudar a crear SolarCity, una empresa de serveis de energia solar que posteriorment va ser adquirida per Tesla i es va convertir en Tesla Energy. El 2015, va cofundar OpenAI, una empresa de recerca sense ànim de lucre que promou la intel·ligència artificial amigable. El 2016, va cofundar Neuralink, una empresa de neurotecnologia centrada en el desenvolupament d'interfícies cervell-ordinador, i va fundar The Boring Company, una empresa de construcció de túnels. També va acordar la compra de la important xarxa social nord-americana Twitter el 2022 per 44.000 milions de dòlars. Musk ha proposat Hyperloop, un sistema de transport d'alta velocitat en el buit.

Infantesa i família
Elon Reeve Musk va néixer el 28 de juny de 1971 a Pretòria, Transvaal, Sud-àfrica.[8][9] La seva mare és Maye Musk (el seu cognom de soltera era Haldeman), una model i dietista nascuda a Saskatchewan, Canadà, si bé va créixer a Sud-àfrica.[10][11] El seu pare és Errol Musk, un enginyer electromecànic sudafricà, pilot i mariner.[12] Té un germà més jove, Kimbal (nascut l'any 1972), i una germana més jove, Tosca (nascuda el 1974).[11][13] El seu avi matern, Joshua Haldeman, va néixer als Estats Units, però era d'origen canadenc.[14] La seva àvia paterna tenia avantpassats britànics i holandesos de Pennsilvània.[15][16]

Després del divorci dels seus pares el 1980, Musk va viure majoritàriament amb el seu pare en una zona residencial de Pretòria.[17][18] Amb el temps, Musk s'ha allunyat del seu pare, a qui considera "una persona terrible... qualsevol cosa maligna que puguis imaginar, ell l'ha feta."[18] Té una mig-germana i un mig-germà de la banda del seu pare.[19][20]

Amb 10 anys, es va interessar per la programació, mentre utilitzava un Commodore VIC-20.[21] Va aprendre programació informàtica mitjançant un manual i, als 12 anys, va vendre el codi d'un videojoc basat en BASIC anomenat Blastar a la revista PC and Office Technology per aproximadament 500$.[22][23] Musk era un nen introvertit i va patir assetjament escolar fins al punt d'haver de ser hospitalitzat quan uns nens el van tirar daltabaix d'unes escales.[24][18][25] Va assistir a l'escola Waterkloof abans de graduar-se a l'Institut de Nois de Pretòria.[26]

Tot i que el seu pare va insistir perquè assistís a la universitat a Pretòria, Musk va decidir anar als Estats Units.[27] Conscient que li seria més fàcil d'entrar als Estats Units des del Canadà, va sol·licitar un passaport canadenc a través de la seva mare, nascuda allà.[28][29][30]

Educació
Mentre esperava la documentació canadenca, Musk va assistir a la Universitat de Pretòria durant cinc mesos. Així va evitar haver de fer el servei militar a sud-Àfrica.[31] El juny de 1989 va arribar a Canadà, però no va aconseguir posar-se en contacte amb el seu familiar a Montreal, així que va viure en un hostal. Aleshores va viatjar cap a l'oest per tal de viure amb un cosí llunyà a Saskatchewan.[32] Va residir allà durant un any, treballant en feines esporàdiques com ara en una granja o en un molí.[33] L'any 1990, Musk va entrar a la Universitat de Queen's, a Kingston, Ontario.[34][35] Dos anys més tard, va traslladar-se a la Universitat de Pennsilvània on l'any 1997 es va graduar en econòmiques i física.[36][37][38]

L'any 1994, Musk va fer dues èpoques de pràctiques a Silicon Valley: en una empresa d'emmagatzematge d'energia anomenada Pinnacle Research Institute, que investigava supercondensadors per a emmagatzematge d'energia, i a l'empresa de Palo Alto Rocket Science Games.[39] Bruce Leak, antic enginyer en cap de Quicktime per a Apple que havia contractat Musk, va assegurar: "tenia energia il·limitada. Els joves d'avui en dia no tenen ni idea de com funciona el maquinari, però ell tenia un passat com a modificador de programes d'ordinador i no li feia por de trobar solucions a problemes."[40] L'any 1995, Musk va ser acceptat per a un doctorat en ciències dels materials i física d'energia a la Universitat Stanford, a Califòrnia.[41] Musk va intentar trobar feina dins de Netscape però mai va rebre resposta a les seves sol·licituds de feina.[29] En dos dies, va deixar Stanford, decidint en comptes d'això unir-se a la bombolla puntcom i llançar una empresa d'internet.[42]
    """

    summary_tempalte = """
        Dada la informacion {information} sobre una persona quiero que crees:
        1. Un resumen corto
        2. Dos hechos intresantes sobre ella
    """
    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_tempalte
    )

    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    chain = summary_prompt_template | llm
    response = chain.invoke(input={"information": information})

    print(response.content)


if __name__ == "__main__":
    main()
