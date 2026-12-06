import re, pathlib, glob

BASE = pathlib.Path("custom_components/kitchen_cooking_engine/www/recipes/fish")

T = {}

T["oily_fish/baltic_herring.md"] = """Strömming är Östersjöns egen sill, *Clupea harengus membras* — samma art som atlantisk sill men en egen underart, mindre (15–25 cm, 40–80 g hel) och magrare, med tydligare sötma och mindre fett. I svensk fiskdisk säljs den hel och rensad, som filé, som fjärilsöppnad *strömming* och saltad i hink, och den rökta varianten heter **böckling**. Den klassiska svenska rätten är strömmingsflundran: två filéhalvor som viks runt en fyllning av persilja och purjolök och sedan steks i smör eller gräddas i ugn. Fisken är så liten att den blir klar på minuter — 63 °C är genomstekt, men det är skinnet, det ogenomskinliga köttet och tiden som avgör. Sonden sätts i den tjockaste delen av de ihoplagda filéerna, aldrig mot ryggraden."""

T["oily_fish/baltic_herring-boil.md"] = """Kokning är den vardagliga metoden på båda sidor Bottenviken: salt strömming kokas sakta i lätt saltat vatten, ibland med en skvätt mjölk, och spadet tas till vara som sky till potatisen. Fisken ska bara sjuda — ett hårt uppkok gör filéerna mosiga och drar ur sältan ojämnt. Salt strömming vattnas ur först om den är hårt saltad; färsk strömming saltas lätt i stället."""

T["oily_fish/baltic_herring-braise.md"] = """Bräsering är den östra Östersjöns metod — rysk *salaka* och lettisk *reņģes sautētas* — där rensad strömming läggs på en bädd av långkokt lök och grönsaker med lite vätska eller grädde och får bli klar under lock. Fisken ångas ovanför bädden i stället för att koka sönder, och den feta smaken går ut i såsen. Håll grytan på svag sjudning; strömmingens tunna ben och lösa kött tål inget kraftigt kok."""

T["oily_fish/baltic_herring-grill.md"] = """Grillad strömming har två äldre svenska former: *glödstekt*, där fisken läggs direkt på glöden (i äldre tid ibland inlindad i tidningspapper), och *halstrad*, där små färska fiskar grillas över öppen eld och vänds en gång. Strömmingen är så fet att den sköter sig själv — salta den strax före grillning och vänd varsamt med en stekspade så att filéerna inte faller isär. Den är klar när skinnet släpper från gallret och köttet är ogenomskinligt hela vägen in till benet."""

T["oily_fish/baltic_herring-oven_bake.md"] = """Ugnsbakad strömming är i Sverige liktydigt med **strömmingslåda**: fjärilsöppnade strömmingar viks runt en fyllning av persilja och purjolök, läggs i smord form och täcks av grädde smaksatt med senap eller kaviar, varefter formen gräddas till gyllene yta. Grädden tar upp fiskens fett och blir till såsen, och fisken blir klar samtidigt som formen får färg. 200 °C räcker; gräddar man längre blir filéerna torra trots grädden."""

T["oily_fish/baltic_herring-pan_fry.md"] = """Pannstekt strömming är den mest svenska av alla tillagningar: filéer eller flundror vänds i grovt rågmjöl eller ströbröd och steks snabbt i smör på medelhög värme, några minuter per sida. Paneringen skyddar det tunna köttet och ger en krispig yta som står emot den feta fisken, och smöret får ta färg men inte brännas. Stek få fiskar i taget — lägger man för många i pannan sjunker värmen och paneringen suger fett i stället för att bli knaprig."""

T["oily_fish/baltic_herring-smoker.md"] = """Varmrökt strömming heter **böckling** — ordet är inlånat från nederländskan och betyder "liten bock" — och till rökning väljs de större sommarfiskarna; de små äts hellre stekta. Fisken saltas lätt eller vattnas ur om den är saltsaltad, hängs eller läggs på galler och får rökas vid 70–90 °C tills skinnet är fast och köttet ljust och saftigt. Ät böcklingen varm med potatis eller kall på knäckebröd; den håller sig bara några dagar i kyl."""

T["oily_fish/eel.md"] = """Ål (*Anguilla anguilla*, europeisk ål) är en lång, slemmig och extremt fet fisk — 15–25 g fett per 100 g, bland det fetaste som finns i fiskdisken — med tjockt skinn och kött som bastar sig självt. I Sverige säljs den i praktiken nästan bara rökt, gravad eller fryst, eftersom ålen är fridlyst för fritidsfiske sedan 2007 och yrkesfisket är hårt reglerat. Rått ålblod är giftigt, och fisken serveras därför alltid tillagad, minst 63 °C, så att kollagenet bryts ned och fettet renderar. Skinnet är segt och gummiartat om det inte krispas upp i hög värme. Klassikerna i Sverige är rökt ål på julbordet och ålagillets kokta ål med dill och äggsås."""

T["oily_fish/eel-braise.md"] = """Bräserad ål är en av de stora bortglömda traditionerna: belgisk *paling in 't groen* med syrlig örtsås, fransk *matelote d'anguille* på rödvin och den kinesiska *hóngshāo mán yú* med soja och ingefära bygger alla på samma sak — det feta ålköttet får sjuda i en smakrik vätska tills skinnet mjuknar och fettet går ut i såsen. Ålen behöver längre tid än de flesta fiskar; räkna med 20–30 minuters försiktig sjudning och vänd den inte i onödan, den är mjuk redan innan den är klar."""

T["oily_fish/eel-grill.md"] = """Grillad ål är en av världens mest betydelsefulla fiskrätter: den japanska *unagi kabayaki* — fjärilsöppnad ål som grillas över glöd och penslas med söt soja (*tare*) — har odlats i århundraden, och i Sverige grillas ål på samma sätt över glöden med salt eller en enkel glaze. Det tjocka skinnet ska ligga mot den starka värmen så att det krispar och fettet renderar ut; annars blir skinnet segt och fisken fet i munnen. Vänd ofta och pensla mot slutet, så att glazen inte bränns innan fisken är genomvarm (63 °C)."""

T["oily_fish/eel-oven_bake.md"] = """Ugnsbakad ål är det mildare alternativet till grill och panna och är starkast förankrad i Italien, där *anguilla* bakas eller rostas till julaftonens *la Vigilia di Natale*. Ålen läggs i form med vitlök, lagerblad och lite vitt vin eller tomat och får gå i ugn tills skinnet är fast och fettet har runnit ut i formen. Eftersom köttet är så fett tål det ugnsvärme bra, men det ska inte torka ut — håll koll på innertemperaturen (63 °C) snarare än på klockan."""

T["oily_fish/eel-pan_fry.md"] = """Pannstekt ål skivas eller filéas och steks i smör eller i det egna fettet på medelhög värme. Ålen bastar sig själv — fettlagret under skinnet smälter och håller köttet saftigt — så den behöver ingen panering eller extra fett, bara tid att få skinnet krispigt. Lägg skinnsidan ned först och låt den få färg innan du vänder; fisken är mjuk och går lätt sönder."""

T["oily_fish/eel-smoker.md"] = """Varmrökt ål är en av ålens bästa former: den långa, milda värmen renderar fettet, gör köttet fast och gör skinnet lätt att dra av eller krispa upp efteråt. Ålen saltas lätt och röks vid 70–80 °C tills den är gyllene och fast; den feta ytan tar upp röken djupt i köttet. Rökt ål äts kall i skivor på julbordet eller varm med potatis och pepparrot."""

T["oily_fish/herring.md"] = """Sill (*Clupea harengus*) är den västliga systern till strömmingen: samma art, men fångad i Nordsjön och Atlanten, större och fetare (10–20 g fett per 100 g beroende på säsong). I Sverige skiljer fiskdisken strikt på sill och strömming — sillen är havets fisk och säljs filéad, som dubbelfilé, inlagd (matjes, senapssill, löksill) eller saltad, medan strömmingen hör Östersjön till. Färsk sill är en snabb fisk att tillaga: det höga fettinnehållet gör att den bastar sig själv i pannan eller på grillen och får krispigt skinn vid måttlig värme. Över cirka 68 °C blir köttet torrt och smuligt, så sikta på 63 °C med sonden i det tjockaste partiet bakom skuldran, fri från ryggraden."""

T["oily_fish/herring-braise.md"] = """Den här bräseringen är karibisk: redan rökt och saltad sill (*red herring*) flisas, vattnas ur och får sedan sjuda kort i en sås på tomat, lök, paprika och örter. Det är alltså en tillagning av färdigrök fisk, inte av färsk sill, och sältan måste smakas av innan såsen saltas. Rätten visar hur långt den rökta sillen rest — från Nordsjön till Västindien — och hur salt fisk används som smaksättare snarare än som huvudråvara."""

T["oily_fish/herring-grill.md"] = """Grillad sill utnyttjar fettet: oljan bastar köttet över direkt värme och droppar ned och ger aromatisk rök som sätter sig i skinnet. Fisken grillas hel och rensad, gärna med ett par snitt i var sida så att värmen går in och skinnet inte spricker, och vänds en gång. Salta efter grillning — salt i förväg drar ut vätska ur den feta fisken och gör den torr."""

T["oily_fish/herring-oven_bake.md"] = """Ugnsbakad sill passar den rullade formen: fjärilsfiléer fylls med senap, örter eller pancetta, rullas ihop och bakas i het ugn (200–220 °C). Den höga temperaturen ger ytan färg medan insidan hinner bli precis genomvarm, och fettet håller fisken saftig. Rullarna ska stå trångt i formen så att de inte faller upp, och de ska inte bakas längre än att köttet just blivit ogenomskinligt."""

T["oily_fish/herring-pan_fry.md"] = """Pannstekt sill förekommer i flera skepnader: i Sverige som rågpanerade, ihoplagda filéer som steks i smör, i den japanska vardagsmaten som mjölad hel fisk i het panna och i saltad form där fisken först vattnas ur. Den lilla, feta fisken blir klar på ett par minuter per sida på medelhög värme, och paneringen ska bara precis sätta färg — bränns smöret blir fisken besk. Salta efter stekning, av samma skäl som på grillen."""

T["oily_fish/herring-pressure_cooker.md"] = """Tryckkokning av sill görs av en enda anledning: att mjuka upp benen. I en sluten kokare stiger temperaturen över vattnets kokpunkt, så de små benen och ryggradens kollagen bryts ned långt snabbare än i en öppen gryta, och fisken kan ätas med benen kvar. Metoden kräver vätska och kort tid — sillen är liten, och tryckkokarens övertryck gör att den lätt blir överkokt om man lämnar den för länge."""

T["oily_fish/herring-smoker.md"] = """Varmrökt sill hör till de klassiska rökfiskarna tack vare sitt höga fettinnehåll (10–20 % beroende på säsong): fettet skyddar köttet genom de långa, svala rökfaserna och bär rökaromen in i muskulaturen. Sillen saltas lätt, hängs på galler och röks i stigande temperatur — först torkande, sedan varmrök — tills skinnet är fast och köttet ljust gult. Resultatet äts varmt med potatis eller kallt som rökt fisk på smörgåsbordet."""







T["oily_fish/mackerel.md"] = """Makrill (*Scomber scombrus*) är en slank, stimlevande fisk med blågrön rygg och silverrandig sida, och med upp till 20 g fett per 100 g på hösten är den en av de fetaste fiskarna i fiskdisken. I Sverige säljs den hel, som filé med skinn eller som fjärilsfilé, och den ska helst vara fångad samma dag — makrillens fett härsknar snabbt och histaminbildningen gör gammal makrill oätlig. Det höga fettinnehållet gör den idealisk för torr värme: skinnet krispar och bastar köttet inifrån på grillen eller i pannan, och fisken blir klar på minuter. Koka, ånga eller ugnsbaka den också, men kort — över 68 °C blir köttet torrt. Sonden sätts i den tjockaste delen bakom huvudet, fri från ryggraden; sikta på 63 °C."""

T["oily_fish/mackerel-air_fryer.md"] = """Airfryer är en förenklad pannstekning för makrill: den snabba, heta luften renderar skinnet och krispar det utan att fisken fastnar eller stänker, vilket det feta köttet annars gärna gör i panna. Lägg filéerna med skinnsidan upp och ge dem 8–10 minuter vid 190–200 °C, och kontrollera hellre tidigt än sent. Makrillen är tunn och blir torr av en enda extra minut."""

T["oily_fish/mackerel-boil.md"] = """Kokning av makrill förekommer i recept från flera håll, men instruktionerna varierar: hel fisk som får sjuda sakta, filéer som precis hålls under kokpunkten och grytor som kokas upp och sedan får sjuda. Gemensamt är att fisken aldrig ska koka hårt — det feta, lösa köttet faller sönder och fettet kokar ur. Sjud försiktigt och ta upp fisken så snart köttet är ogenomskinligt."""

T["oily_fish/mackerel-braise.md"] = """Bräsering tillagar makrillen i lite vätska under lock, så att fisken blir klar av värmen från såsen i stället för av strålningsvärme eller vattenbad. Det passar den här fisken av tre skäl: fettet går ut i såsen och smaksätter den, fisken ligger still och faller inte sönder, och salt och syra kan balansera den feta smaken. Håll sjudningen svag och lyft fisken försiktigt."""

T["oily_fish/mackerel-charcoal_grill.md"] = """Grillning över träkol ger makrillen både strålningsvärme och röksmak, och det är den metod där skinnet blir bäst: det krispar och fettet droppar ned på kolen och doftar. Lägg fisken på väl rengjort, oljat galler och vänd en gång — makrillen är mjuk och går sönder vid för mycket handpåläggning. Salta strax före grillning och ta av fisken när köttet precis släpper från benet."""

T["oily_fish/mackerel-grill.md"] = """På grillen möter makrillens feta skinn den direkta strålningsvärmen, så ytan krispar och renderar på några minuter medan köttet bakom ångas i sitt eget fett. Det är metodens definierande begränsning: makrillen är tunn, och en extra minut gör den torr. Grilla på hög värme, vänd en gång och kontrollera mot benet hellre än mot klockan."""

T["oily_fish/mackerel-oven_bake.md"] = """Ugnsbakad makrill täcker både den japanska saltgrillningens ugnsvariant (*saba shioyaki* färdigställd under hög ugnsvärme) och den europeiska långpannan med citron, tomater och örter eller svenska filéer under ett täcke av ströbröd och frön. Torr ugnsvärme passar det feta köttet, men fisken ska inte stå länge: 200 °C och 10–15 minuter beroende på storlek, och innertemperaturen ska just nå 63 °C."""

T["oily_fish/mackerel-oven_broil.md"] = """Grillning i ugn ger stark strålningsvärme ovanifrån och tillagar makrillen snabbt, oftast med skinnsidan ned på en plåt nära elementet. Fettet och skinnet tål den höga toppvärmen, och den korta tiden bevarar saftigheten; recepten anger ogenomskinligt kött som slutpunkt snarare än temperatur. Håll fisken under uppsikt — skillnaden mellan krispigt skinn och bränt är kort."""

T["oily_fish/mackerel-oven_roast.md"] = """Hel makrill i ugn rostas av torr, cirkulerande värme, ofta med örter och grönsaker eller inlindad i folie. Fettet skyddar köttet, men recepten betonar att fisken inte får överkokas; de bedömer färdigheten på ogenomskinligt kött och på att det lossnar från benet. Folie och täckta formar ger en ångigare, mjukare fisk, öppen plåt en fastare yta."""

T["oily_fish/mackerel-pan_fry.md"] = """Pannstekt makrill är snabb och oförlåtande: filéns höga fettinnehåll (upp till 20 g per 100 g på hösten) renderar direkt mot den heta pannan och bastar köttet medan skinnet krispar på minuter. Lägg filén med skinnsidan ned i het panna och pressa lätt med en stekspade den första minuten så att skinnet håller sig plant. Vänd en gång och ta av fisken när köttet just är ogenomskinligt."""

T["oily_fish/mackerel-pan_sear.md"] = """Pan searing av makrill använder het panna och kort kontakttid för att bryna ytan, ofta följt av en kort eftervärmning med avstängd platta i stället för lång stekning. Metoden passar den spanska makrillfilén: skinnet får färg, fisken blir genomvarm av restvärmen och köttet förblir saftigt. Salta efter bryningen så att ytan hinner bli torr och krispig."""

T["oily_fish/mackerel-poach.md"] = """Pocherad makrill tillagas i vätska strax under sjudpunkten, eller i en grund form i mild ugnsvärme. Den låga rörelsen i vätskan skyddar det feta, mjälla köttet från att falla sönder, och fisken tar upp smak av buljong, vin eller mjölk. Håll vätskan på 80–90 °C — aldrig ett hårt kok — och lyft fisken med hålslev när köttet precis är ogenomskinligt."""

T["oily_fish/mackerel-pressure_cooker.md"] = """Tryckkokning av makrill förekommer både som snabb tillagning av filéer och som lång tryckprocess för att mjuka upp benen. Till skillnad från vanlig sjudning är kokaren sluten och recepten använder uttalade tryckinställningar, vilket gör tiden mycket kort och risken för överkokning stor. Använd metoden medvetet — för filéer räcker någon minut, för benmjuka grytor krävs längre tid och rikligt med vätska."""

T["oily_fish/mackerel-saute.md"] = """En fransk sauté är en kort, öppen tillagning i lite hett fett där fisken vänds en eller två gånger för att få färg och bli klar — till skillnad från en het inledande bryning följd av en annan metod. För makrill passar det särskilt bra eftersom fisken är tunn: smör, citron och örter räcker som smaksättning, och fisken ska ur pannan så snart köttet är fast."""

T["oily_fish/mackerel-simmer.md"] = """Sjudning är makrillens stora metod i Öst- och Sydasien: fisken pocheras försiktigt i en smaksatt buljong — miso och sake i Japan, kokos, tamarind och kryddor i Kerala — och det feta köttet, som skulle torka under direkt värme, håller sig silkeslent samtidigt som det tar upp buljongens smak. Håll grytan på svag sjudning och lägg i fisken sist; den behöver bara några minuter."""

T["oily_fish/mackerel-slow_cooker.md"] = """Slowcooker förekommer i en makrillrätt där tomatsåsen med basilika kokar i timmar medan den färska makrillen grillas separat och läggs i såsen vid servering. Källan ger alltså inget stöd för att fisken själv slowcookas, och metoden ska läsas som en sås- och serveringsmetod, inte som en tillagning av makrillen. Det är en ärlig begränsning i underlaget snarare än ett förslag att långkoka en fet, tunn fisk."""

T["oily_fish/mackerel-smoker.md"] = """Varmrökt makrill är en av fiskens finaste former: det mycket höga fettinnehållet gör att köttet bastar sig självt under den låga, rökiga värmen, och rökämnena löses upp i det renderande ytfettet och bärs djupt in i muskeln. Salta fisken lätt och rök den vid 70–80 °C tills skinnet är fast och gyllene. Rökt makrill äts varm med potatis eller kall på smörgås — den är en av de vanligaste rökta fiskarna i svensk butik."""

T["oily_fish/mackerel-sous_vide.md"] = """Sous vide tillagar makrillen i sluten påse i kontrollerat vattenbad, och i recepten följs det av en kort bryning på skinnsidan. Filéerna är tunna och feta, så vattenbadet ger en jämn och repeterbar textur medan den direkta värmen begränsas; den korta bryningen ger tillbaka det krispiga skinnet. Håll temperaturen låg och tiden kort — fisken behöver bara bli genomvarm, inte kokas mör."""

T["oily_fish/mackerel-steam.md"] = """Ångning av hel, kryddad makrill i bananblad (*pepes*) är det sundanesiska svaret på fiskens bräcklighet: paketet håller kvar aromerna mot köttet och fisken blir klar på cirka 25 minuter utan risk att fastna eller gå sönder. Metoden passar alla tunna, feta fiskar och kräver ingen tillsatt fett — bladet och fisken sköter saftigheten. Servera paketet öppnat vid bordet."""


def apply(path, text):
    p = BASE / path
    src = p.read_text(encoding="utf-8")
    body = text.strip() + "\n"
    if re.search(r"## Styckesprofil", src):
        out, n = re.subn(
            r"(## Styckesprofil\n\n).*?(?=\n## |\Z)",
            lambda m: m.group(1) + body,
            src,
            count=1,
            flags=re.S,
        )
        if n != 1:
            raise SystemExit(f"FAILED to replace in {path} (n={n})")
    else:
        m = re.search(r"## Cut profile\n.*?(?=\n## )", src, re.S)
        if not m:
            raise SystemExit(f"NO Cut profile in {path}")
        out = src[: m.end()] + "\n\n## Styckesprofil\n\n" + body + src[m.end():]
    p.write_text(out, encoding="utf-8")


for path, text in T.items():
    apply(path, text)

bad = []
for p in sorted(glob.glob("oily_fish/*.md")):
    s = pathlib.Path(p).read_text(encoding="utf-8")
    if s.count("## Styckesprofil") != 1:
        bad.append(("count", p))
    sv = s.split("## Styckesprofil", 1)[-1]
    for a in ("gutted", "sausage", "fjärilsöp", "gutted och", "scalopp"):
        if a in sv:
            bad.append((a, p))
print("problems:", bad)
print("written:", len(T))
