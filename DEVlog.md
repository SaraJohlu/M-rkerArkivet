# Developer Logg 

Film och bok tracker med möjlighet till att skriva en kommentar kring filmer samt böcker som man har läst/sett. Och sedan också ranka dem med 1-5. Man ska också kunna leta efter film eller bok genom api och kunna lägga till de i en vill läsa/se lista.

### 2026-12-17: Startar upp

**Vad har jag gjort:** \
Påbörjat ett nytt projekt. Idag har jag startat upp backend, kommer använda mig av python i denna applikation. Har dessutom startat upp det i em virtuell utvecklingsmiljö.
Jag har också satt upp en .env file för den information som sedan inte ska visas på Github.

**Vad har jag lärt mig:** \
Att påbörja en backend mapp med att installera python. Har också startat upp denna virtuella arbetsmiljön som ska funka som en isolerad miljö just i denna backend mapp, istället för att den då ska lägga sig och störa alla filer på datorn. \
Detta gjorde jag genom att skriva in i terminalen: \
`py -m venv venv`

Därefter aktiverar jag miljön genom att skriva: \
`source venv/Scripts/activate`

När då den aktiveras så kommer (venv) att synas längst ner i vänster hela tiden.
Därefter installerar jag fastAPI genom att skriva: 
`pip install "fastapi[standard]"`

### 2026-12-18: Fortsätter med att få Backend att fungera

**Vad har jag gjort:** \
Idag har jag jobbat med att bygga upp min databas och egna API med att hämta data från gratis api för böcket och även för filmer, just för att man ska kunna söka efter en film utan att behöva lägga till den i en egen hårdkodad film/bok databas.
Jag har också redan nu delat upp i olika filer för att hålla det så rent som möjligt i alla filer.

**Vad har jag lärt mig:** \
Jag har också läst på lite extra på CORS och vad det egentligen gör. Kommer att fylla i det i min kunskap.tx
Det har handlat mycket om backend och frontend kopplingar idag även fast jag inte har påbörjat min frontend än. Men har börjat lära mig hur en fetch ansökan via backend, specifikt med python, fungerar.
Äntligen känner jag lite gnista igen, speciellt när man ser att det börjar fungera som det ska. Det ska bli spännande att få fortsätta till nästa nivå.
