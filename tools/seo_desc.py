"""Meta-omschrijvingen (de tekst onder de titel in Google) voor de pagina's met de meeste vertoningen (GSC 28 dgn, 13 dec).
Doel: meer klikken. Antwoord + voordeel + actie, max ~155 tekens. Idempotent."""
import json, os
C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content')
D = {
 '': 'Elektricien in Amersfoort nodig? Groepenkast, keuken, thuisbatterij of storing: vaste prijs vooraf, eigen monteurs en 24/7 bereikbaar op 085 303 92 93.',
 'kennisbank-groepenkast-zelf-vervangen': 'Groepenkast zelf vervangen mag niet zomaar: lees wat de NEN 1010 vraagt en wat de risico\'s zijn. Liever zeker? Wij doen het met vaste prijs vooraf.',
 'kennisbank-groepenkast-vervangen-kosten': 'Wat kost een nieuwe groepenkast? Zie wat de prijs bepaalt: aantal groepen, 1- of 3-fase en de bedrading. Daarna een vaste prijs, na foto\'s of opname.',
 'groepenkast-uitbreiden': 'Groepenkast vol? Wij plaatsen een extra groep voor inductie, oven, warmtepomp of laadpaal, of adviseren eerlijk als vervangen slimmer is. Vaste prijs.',
 'kennisbank-elektrische-schok': 'Schok van een stopcontact of apparaat gehad? Dit doet u direct, zo vindt u de oorzaak en daarom laat u het altijd nakijken. Storing? 24/7 bereikbaar.',
 'kennisbank-tussenmeter': 'Stroomverbruik apart meten voor laadpaal, appartement of bedrijfsruimte? Lees wanneer een tussenmeter handig is en hoe wij hem plaatsen.',
 '3-fase-aansluiting': 'Van 1-fase naar 3-fase voor inductie, warmtepomp of werkplaats? Wij maken uw groepenkast klaar en helpen met de aanvraag bij de netbeheerder. Vaste prijs.',
 'kennisbank-aansluiting-verzwaren': 'Aansluiting verzwaren voor inductie, warmtepomp of laadpaal? Zo werkt het, dit doet de netbeheerder en dit regelen wij in uw meterkast.',
 'kennisbank-meterkast-opruimen-verplaatsen': 'Meterkast verplaatsen bij een verbouwing of aanbouw? Lees wie wat doet, hoe lang het duurt en waarom u het vroeg moet plannen. Wij helpen van A tot Z.',
 'elektrotechnische-installaties': 'Elektra aanleggen of vervangen bij een verbouwing, uitbouw of oude bedrading? Volgens NEN 1010, met nieuw groepenschema en een vaste prijs vooraf.',
 'kennisbank-koelkast-vriezer-groep': 'Moet een koelkast of vriezer op een eigen groep? Kort antwoord, de reden erachter en wanneer u beter een groep laat bijplaatsen.',
 'kennisbank-scios-scope-8-10': 'Verzekeraar vraagt om een Scios Scope 8 of Scope 10 inspectie? Lees wat het verschil is, wat er gecontroleerd wordt en wat u met de uitkomst doet.',
 'kennisbank-geen-aarding': 'Geen aarding of stopcontacten zonder randaarde? Zo herkent u het, daarom is het gevaarlijk en zo lost de elektricien het op.',
 'kennisbank-aardlekautomaat-of-aardlekschakelaar': 'Aardlekschakelaar of aardlekautomaat: wat is het verschil en waarom heeft een nieuwe groepenkast er één per groep? Helder uitgelegd door onze elektricien.',
 'kennisbank-buitenstopcontact': 'Buitenstopcontact voor tuin, hogedrukreiniger of kerstverlichting? Welke uitvoering u nodig heeft en waarom een aardlek erbij hoort. Wij plaatsen hem.',
 'inductiekookplaat-aansluiten': 'Van gas naar inductie? Wij leggen de kookgroep en perilex aan, 2- of 3-fase, en sluiten uw kookplaat veilig aan. Vaste prijs vooraf.',
 'kennisbank-rookmelders-verplicht': 'Rookmelders zijn verplicht in elke woning. Lees waar ze moeten hangen, welke soort u kiest en wanneer gekoppelde melders handig zijn.',
 'storingen': 'Stroom uitgevallen, aardlek die blijft afslaan of brandlucht? Onze elektricien is 24/7 bereikbaar in Amersfoort en omgeving: bel 085 303 92 93.',
 'kennisbank-keuken-planning-weken': 'Hoe lang duurt het voorbereiden van een keuken, van sloop tot schilderwerk? Een eerlijke planning in weken, inclusief droogtijd.',
}
mf = os.path.join(C, 'manifest.json'); m = json.load(open(mf, encoding='utf-8'))
for k, v in D.items():
    assert len(v) <= 165, (k, len(v))
    if k in m: m[k]['desc'] = v
json.dump(m, open(mf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(D))
