# The census of Wallachia, 1831

I. Donat, I. Pătroiu, D. Ciobotea, *Catagrafia obștească a Țării Românești din 1831*, Craiova, 1999
([scan](https://archive.org/details/catagrafia-tarii-romanesti-din-1831)). The originals burned in 1944, except those of Dolj; the editors
rebuilt the tables from the state archives. For each village they give the estate, its kind, how it was held, by whom, the families and the labourers.

How the villages were read and matched: [Hotar's notes](https://github.com/costinfl/hotar/blob/main/docs/sources-1831.md).

## What was read

3,552 rows in 18 counties and 160 plăși and plaiuri. They are in `data/1831/holdings.csv`; see [NOTICE.md](../NOTICE.md).

- **Holders**: each was read twice and joined word by word. 3,537 rows have one; in 705 the readings differed, mostly by a letter, and
  the row said `owner` in `check`. On 2026-12-29 all of these were compared with the page image, by Claude and not by a person, and no row says `owner` now.
  In the last 646 of them 275 cells were corrected, about 70 only in the punctuation. In 243 other rows a point stood
  between two names; these were compared too, and 234 corrected. The scan often lost the tail of a comma, so a point between names is read as a comma,
  except after a word cut short (*răp.*, *logof.*) and once where a new sentence begins.
- **Two rows were missing until 2026-12-29**: Găița și Pietroiu de Jos (Stelnica, Ialomița, no. 18) and Vulpeni (Oltețul de Sus, Romanați, no. 8 in the book). Ids
  never change, so Vulpeni is `7a`, and from Găvănești on our numbers in that plasă are one lower than those of the book. The end of every plasă was
  compared with the book, and no other row is missing there. Pietroiu de Jos has no point in Hotar yet, so the row is shown at Găița.
- **Doubtful splits**: the 80 rows where the split into holders was not sure were compared with the page image on 2026-12-30, by Claude and not by a person, and 24 others where
  a capital I had been read as a small l (*lancu*). 36 rows were corrected, five of them only in a point between two names of the estate, read as a comma as above.
- **Estates**: 260 names were marked `estate` in `check`. All were compared with the page image on 2026-12-29, by Claude and not by a person;
  none is marked now. An estate that the book prints as a dash has no name in the table.
- **Families**: the numbers of about 1,900 rows were compared with the page image. In 82 of the 145 plăși with a printed total the sum is exactly
  that total, and in 129 it is within 2%. What remains is mostly rows without numbers in the book, or misprints in it.
  Nine more numbers were corrected on the page on 2026-12-29.
- **Known oddities**: misprints are kept as printed. One village of plaiul Dâmbovița has 1391 families, where the total
  of the plai leaves room for 141. The printed 121 labourers of plasa Telega are those of its last village.

## What it can and cannot say

- It names the holder in 1831, and often the rank or office, the wife or heirs (*casa răposatului…*), and the number of ancestral
  shares (*trei moși*) of free peasants.
- It gives no area, no boundary, no way of acquiring, and no share.
- One person appears in many spellings and ranks. Joining them is the work of phase 2.

## Later sources to look for

| When | What |
|---|---|
| before 1831 | documents of sale and inheritance; *Documente privind istoria României*; genealogies |
| 1838, 1845, 1854 | the later censuses, in the state archives |
| 1863 | the secularisation of monastery land |
| 1864 | the rural law: lists of peasants given land, by estate |
| c. 1900 | *Marele dicționar geografic*, already used in Hotar, often names the owner of an estate |
| 1921, 1945, 1949 | the lists of the expropriations |

**The dictionary, looked at on 2026-12-30.** Its county volumes came before it and say more about each commune. *Dicționar geografic al județului Prahova* (Paulina Brătescu, Moruzi
and others, 1897) is on archive.org (`dictionar-geografic-al-judetului-prahova`), marked public domain there. The owner is mostly named in the sentence about the peasants who got land in 1864,
and for land of the state or of the Eforia with the monastery that held it before. That sentence says who held the estate at some time from 1864 to 1897, not when: at Ciumați it names the
Crown Domain, which is of 1884, and at Sălciile a Bărcănescu, though others held it from 1869 and sold it in 1883 (Soare). Of the 142 communes read by a script, 98 have the sentence, and about 58 seem to name an owner in it.
The scanned text has many errors, so every name has to be compared with the page.
Plasa Câmpul was read and compared with the pages on 2026-12-30, by Claude and not by a person: 13 of its 16 communes name an owner. Not in the table: Hătcărău, where *Eforia Crețulescu* can be
the name of an estate, and Baba Sima in Fulga (the state, before of Stavropoleos), which has no row in 1831.
Plasa Cricov, read in the same way: 9 of its 18 communes name an owner of 1864–1897, and two more an older one (Bucov in 1791, Coslegiu in 1826). Not in the table, because no estate of 1831 is known
to be theirs: Urlați (*Stăncesca*, of the monastery Colțea, p. 539; two small pieces of the Eforia, p. 603), and in Ceptura *Căldărușanca* and *Radu-Vodă* (the state). Private forests are left out too.
Plasa Podgoria, read in the same way: 14 of its 18 communes name an owner. Pleașa, Podenii Noi and Chiojdeanca (free peasants, but no row of 1831) give nothing for the table, and Măgurele is left out because its article
speaks of free peasants in a commune of several villages, where the census has boyars. Not in the table, because no estate of 1831 is known to be theirs: *Cernătești* (the state, before of the monastery Glavacioc, p. 115),
*Tisa* (the state, before of Slobozia, p. 587) and *Pantazi* (the Eforia, p. 308). "Moșnenii" (free peasants) is written as the owner where the article says that the people of the village are free peasants.
Plăși Târgșor and Filipești, read in the same way. Left out: *Găgeni* (Nicolae Brâncoveanu, in an undated charter; the book itself is not sure which of two villages called Găgeni is meant, p. 209–210), *Târgșoru-Vechiu* under the
Moruzi family (the book gives two accounts, p. 252 and p. 569–570), *Florești* (it speaks of the owner without a name; the Cantacuzino family built the church, p. 203), *Hăbudu-Scutașu* (the Eforia, p. 233; no row of 1831), and *Edera*,
*Popești*, *Tăriceni* and *Dârmănești*, where no owner is named. Three estates that the state had sold carry their buyers: Pietra and Găvana (Dr. Turnescu, 1888) and Pisculești (Colonel Carcalețeanu).
Plasa Crivina and the mountain districts Prahova and Peleș, read in the same way; some of their estates were in the county of Dâmbovița in 1831. Left out: *Crivina* (the state, before of the monastery Gorgota, sold, the
buyer is not named, p. 154; the census has a private owner), *Pucheni* under the widow of Rasti (no date, p. 471; the census names her too), *Câmpina* under Grigore Bujoreanu (his gift to Cernica has no clear date, p. 101–102), *Bărcănești*, *Pietroșani*,
*Românești*, *Râfov* and *Comarnic*, where the article names no owner of 1864–1897, and the mountains and forests of the Peleș, which have no row of 1831.
The mountain districts Telejen and Vărbilău, read in the same way, end the county; in 1831 most of them belonged to the county of Săcuieni. Left out, because the articles name no owner, or only an estate without saying whose it was:
*Homoriciu* (four estates, one of the monastery Cotroceni, p. 236), *Bughea de Jos* (p. 84), *Cătunu* (p. 99–100), *Cerașu* ("the owners", p. 113), *Bătrâni* (p. 49–50), *Izvoarele* apart from the parts of the state (p. 242), *Livadea* (private
estates and the state, p. 254), *Olteni* with *Ștubeiu* and *Valea Stâlpului* (the state and a private owner, p. 301–302), *Târlești* (p. 572) and *Vâlcănești* (p. 630; D-l Dimitrie Păcurețeanu has only the mineral waters). *Gura Vitioarei* (the
state, before of Mislea, p. 230) and *Slănic* (p. 523) have no row of 1831. *Misleanca* (the state's Găgeni-Mislea, p. 210, 280) may be the estate of 1831 at Plopeni, but the book does not place it.

**The dictionary of Ilfov.** C. Alessandrescu, *Dicționar geografic al județului Ilfov*, 1892, is on archive.org (`dictionar-geografic-al-judetului-ilfov`), marked public domain there. It has an article for each village,
which mostly says who owns the land at the time of the book, so these claims have the year 1892 twice. Some articles also name an older owner, with the year when the village was founded, as its people tell it; where the
book says "about", the note says it. In names only é, ó and the mute ĭ of the time are written as today. The hectares that it gives for the owner and for the peasants are not in the table.
Where one village of 1892 is on several estates of 1831, its owner is written at each, with `estate` unsure. Where several villages stand against several estates, nothing is written unless a name decides, as "Cantacuzino" does at Crețulești.
Plasa Snagov was read and compared with the pages on 2026-12-30, by Claude and not by a person. Left out, because the village has more than one estate and more than one owner: *Giulești* (Elena Isvoranu, p. 195; Al. Costescu, p. 196),
*Cosoba* (I. Niculescu and C. Grădișteanu, p. 140), *Sterianu de Mijloc* and *de Jos* (C. Presan and I. Goruneanu, p. 351). Left out, because no estate of 1831 is known to be theirs: *Brezoia* (the Metropolis until 1850, then Colonel Nicolae Bibescu,
in 1892 G. D. Vernescu, p. 42), *Drugăneasca* (G. D. Vernescu, p. 173), *Poenari-Vulpești* (G. Bedros, p. 312), *Crevedia de Jos* (N. Stefănescu, p. 151), *Luceanca* (Faca, then Păltineanu, then A. Vanicu, p. 249–251), *Periș* and the other
villages of the Crown Domain around Cocioc, *Cacaleți* (N. Ionide, p. 101), *Săftica* (C. D. Gealep, p. 336), *Sărindăreanca* (N. L. Gherasi, p. 337), *Ciolpani* (I. Popescu, p. 122), *Călugăru*, *Hanu de Pământ* and *Pajerea* in Tărtășești
(p. 106, 209, 294), *Săbăreni* (the state) and *Gulia* and *Rudeni* (their people). Mogoșoaia, with Chitila and Odăile, had one owner, Movilă.
Plasa Sabaru was read and compared with the pages on 2026-12-31, by Claude and not by a person. In 1831 its villages were in plăși Sabarul de Sus and de Jos of Ilfov, but also in Bolintinului of Dâmbovița and in Ogrăzeni and Bălții of Vlașca.
A second name in the article decides for some: *Pălănguța lui Florescu*, *Copăceni-Carada*, *Copăceni de Jos (Giulești)*. *Cornetu* is put at Cornetul din Vale, whose holder of 1831 is Alexandru Scarlat Ghica, for the Alecu Ghica of its article.
Left out, because no estate of 1831 is known to be theirs: *Joița* and *Ghionoaia* (Gr. Cerchez, p. 245–246, 195), *Ileana* or Brobojiți (D. I. Apostolescu, p. 215), *Țigănia* (the state, p. 371; perhaps the Aleșii of the monastery Mihai Vodă),
*Bolovani* (N. Delide and G. Mântulescu, p. 35), *Buturugeni* (G. Enescu, p. 100), *Plopi* (the heirs of I. Lăscărescu, p. 308), *Saxoni* (Dr. A. Fotino, p. 335), *Posta* (N. Turnescu, p. 320), *Drugănești* by the Argeș
(the church Sf. Ilie and Natalia Fănuță, p. 174), *Gogora* (Cleopatra Drugănescu, p. 197), *Icoana* (p. 213), *Ciutați* (G. Mavrache, p. 126), *Olteni* and *Ordoreanu* (T. Metaxa, p. 285, 291), *Olteni-Călțuna* (D. Frangulea, p. 285),
*Copăceni-Sf. Ioan* and *Dumitrana* (their people, p. 137, 176), *Hagi Dina* (sold to the people in lots, p. 209). Left out, because the name does not decide: *Măgurelele-Otetelișanu* (the house Otetelișanu, p. 294), which may be Măgurelele lui Vrana,
and an owner of 1892 for Copăcenii Bujorencii. *Valea Dragului*, *Ciocoveni* and *Ghimpați* are in plasa Negoești in 1892.
Plasa Dâmbovița was read and compared with the pages on 2026-12-31, by Claude and not by a person. In 1831 its villages were in plăși Dâmboviței de Sus and de Jos, with *Berceni* of Bălăceanu and *Ștubeiu Clucerului* in Sabarul de Jos.
Left out, because several villages are on several estates: *Orăști* and *Orasca* (I. G. Daniilescu, M. Balș and N. D. Amira, p. 290), for the four estates Orăști of 1831. Left out, because no estate of 1831 is known to be theirs:
*Colintina* (the house Ghica, p. 134), *Cioplea* and *Bârzești* (T. Eftimiu and D. Voreas, p. 123, 25), *Dămăroaia* (Cons. I. Stoicescu, p. 157), *Grefoaicele* (A. Pascal, p. 204), *Aleși-Pasărea* (C. C. Stefănescu, p. 13), *Andronache* (G. Nicolescu, p. 14),
*Bădulesa*, *Dimache*, *Perișoru* and *Zoicaru* (N. I. Gherasi, p. 22, 162, 303, 390), *Boldu* and *Cozieni* (their people, p. 31, 141), *Cula* (Efr. Gherman, p. 154), *Filastache* (Gr. G. Cantacuzino, p. 183), *Posta* (the house Otetelișanu, p. 319),
*Potoceanca* (I. Paplica, p. 321), *Runcu* and *Ștefănești-Pasărea* (the state, p. 332, 350), *Șerbănești* (I. Dimitriade, p. 358), *Zlătăreanca* (Ecaterina Călinescu, p. 390), and the villages *Progresul* and *Renașterea* of the însurăței (p. 324, 329).
Plasa Mostiștea was read and compared with the pages on 2026-12-31, by Claude and not by a person. In 1831 its villages were in plăși Mostiștea and Gherghiței de Jos, with *Podari* and *Sulimanu* in plasa Obileștilor.
A second name in the article decides for some: *Netezești* of the family Serghiescu, *Gagu* of Docsache, *Merișeasca* of Merișescu (doubtful). Left out, because several villages are on several estates: *Ileana-Gherman* (Frați Gherman, p. 215) and
*Ileana-Papadopolu* (I. C. Papadopolu, p. 215), for Ileana Trăsnii and Ileana Tocilescului; the clucer Trăsnea also had Podari, which is of Gherman in 1892, but this does not decide. Left out too is the other part of *Goștilele*, of the clucer Trăsnea.
Left out, because no estate of 1831 is known to be theirs: *Cândeasca* (C. Cioflan, p. 110–111), *Bordeele* (I. C. Papadopolu, p. 35), *Vânători* (I. Pascu, p. 385), *Movileanca* (G. Z. Nicolau, p. 271; perhaps the part of Iancu Movilă at Răsimnicea),
*Sinești-Vechi* (the state, before of Sf. Gheorghe Nou, p. 338–339), *Sinești-Noui* and *Roșiori* (the însurăței, p. 339, 331) and *Dridu-Movila* (the state, before of the monastery Dealului, p. 172–173).
*Piscurile*, *Malamucu*, *Rătești* and the other rows of the two plăși have no article with an owner in this plasa.
Plasa Negoești was read and compared with the pages on 2027-01-01, by Claude and not by a person. In 1831 its villages were in plăși Negoeștilor and Obileștilor, with *Valea Dragului*, *Ciocoveni* and *Ghimpați* in Sabarul de Jos.
There are two villages *Pârlita*: the one by the Mostiștea (Efrosina Gherman) is the estate of 1831, the one by the Dâmbovița (L. Sabeca, p. 302) has no row. Left out, because no estate of 1831 is known to be theirs: *Gălbinași* (Smaranda Rasti, p. 193),
*Ștefăneasca* (the heirs of I. Alexiu, p. 350), *Moara-Nouă* and *Măcelaru* (the state, p. 272, 257), *Dona* (T. H. Velciu, p. 168), *Petrăchioaia* (Al. Lenși, p. 304), *Albeanu* (C. Mănciulescu, p. 13), *Chiricuța* (P. Rîureanu, p. 119),
*Gologanu* (the Eforia, p. 197), *Sulacolu* (Al. Sulacolu, p. 356), *Călăreți* (C. Atanasiu; the polcovnic Odobescu founded it in 1843, p. 104), *Pitișteanca* (G. Pitișteanu, p. 306), *Șeinoia* (the brothers Manolescu; the serdar Șeinoiu founded it
in 1853, p. 358), *Paicu* (Sp. Gazoti, p. 294), *Buzoeni* and *Orășani* (prince N. Bibescu, as at Obileștii Noi, p. 101, 291), *Lacu-Cocorului* (Elena C. Cornescu, p. 246), *Frecați* (its people, p. 187), *Nana* (the însurăței, p. 274), and the estates
without a village *Lunca Budești* (General Manu and P. Chirițescu, p. 96–97), *Orasca* (E. A. Gugiu, p. 290) and *Zamfira* (Colonel Logadi, p. 389). *Hotaru Herăști*, *Polcești* and *Ciorani* have no article with an owner in this plasa.
Plasa Oltenița was read and compared with the pages on 2027-01-01, by Claude and not by a person; with it the dictionary of Ilfov is done. In 1831 its villages were in plăși Oltenița, Obileștilor, Ciocăneștilor and Negoeștilor of Ilfov and Bălții of Vlașca.
The articles on the estates of the state often name the monastery that had them before, and it agrees with the census: *Tatilile* of 1831 is *Tatina* of 1892 because both were of Mărcuța. At *Surlari* they differ (Pantelimon in 1831, the skete Găiseni in the book).
Left out, because no estate of 1831 is known to be theirs: *Curcani*, *Luptători*, *Zboiu* and *Talaba* (the însurăței, p. 155, 254, 389, 359), *Clinciu* by Spanțov (the state and the însurăței, p. 128), and the estates *Clinciu* by Chiseletu (the state, before of Sărindar, p. 128)
and *Valea Căpitanului* (the state, before of the Metropolis, p. 379). *Sătucu* and *Hagi Gherghe* have no article. The other rows of plasa Ciocăneștilor have no article with an owner in this plasa.

**The dictionary of Buzău.** B. Iorgulescu, *Dicționar geografic al județului Buzău*, 1892, is on archive.org (`dictionar-geografic-al-judetului-buzau-iorgulescu-b.-1892`), marked public domain there. It has an article for each estate, but seldom names a private owner: it names the state, with the monastery that had the estate before, the free peasants, and institutions.
Plasa Câmpului was read and compared with the pages on 2027-01-01, by Claude and not by a person. In 1831 its villages were in plăși Câmpului and De peste Buzău, and its scattered plots *Bădenii-Miluiți* are *Miluiți* of plasa Sărății.
Left out, because the book says only that they are private, or names nobody: *Bentu*, *Bălhacu*, *Movila Oii*, *Cilibia*, *Luciu*, *Căldărești*, *Padina*, *Sălcioara*, *Zmeani*, *Moisica*, *Mânzu*, *Gomoești*, *Săgeata*, *Coitești*, *Băjani*, *Focșănei*.
Left out, because it is not sure which estate of 1831 they are: *Largu-Banului* and *Largu-Mărginenului* of the state (p. 286; *Largu* of 1831 had a private owner, and the book has a third estate there, *Lărgenca*), *Moisica-Banu* and *Focșănenca*, before of the state (p. 336, 228), *Ciorii-Cotu* of the state (p. 169, sold in 1741 to the bishop of Buzău).

Plasa Tohani was read and compared with the pages on 2027-01-01, by Claude and not by a person. In 1831 its villages were in plăși Tohani and Câmpului and in plaiul Despre Buzău of the county Săcuieni, and two in plasa Gârbovi of Ialomița; some villages of the old plasa are in communes of plasa Sărata in 1892, and were read too.
Estates that the book calls "once of the state" have the years between 1864 and 1892. In the table of 1831 *Mărgineanu de Jos* and *Haimanalele ot Mărgineanu* have the same owners, so both have the same claims here, with a doubt at the second.
Left out, because the book says only that they are private, or names nobody: *Baba Ana*, *Istău*, *Boldești* (called also *Lahovăreasca*, p. 50), *Fefelei* (in four parts named *Mareș*, *Brezeanu*, *Lungeanu* and *Biserica*, p. 223), *Vădenii din Tohăneanca*, *Tohăneanca Ungureni* (in four parts named *Rușescu*, *Crăciunescu*, *Leonida* and *Stoica*, p. 501).
Left out, because it is not sure which estate of 1831 they are: *Glodeanu-Sidiru*, once of the state, before of Cotroceni (p. 250), *Râncaciov* of the state (p. 423), *Casotta*, *Scorțianca* of a C. Scorțianu in 1842 (p. 9), the land of the Episcopia at *Găgenii-Vintileanca* (p. 423), and the town Mizil, which Safta Brâncoveanu sold in 1828 to General Nicolae Mavru, whose son-in-law Ioan Cantacuzino had it until 1866 (p. 328).
*Malu Roșu*, *Vierii Minii Postelnicelu*, and *Risipiți* have no article in the book, and *Călugăreni* was then in the county of Prahova.

Plasa Sărata (*Sărății* in 1831) was read and compared with the pages on 2027-01-01, by Claude and not by a person.
At Stâlpu the two parts of the family Filitis have the years between 1831, when the census names căminarul Alecu Ghica, and 1892. The book calls the Ghica of Stâlpu *Alecu Ghica, Căciulă-mare* (p. 472), so the căminar is probably the Alexandru Ghica of that nickname (see `builders/tables/people.csv`). He had also *Sătucu*, in the commune Cândești, where he settled people from the mountains by 1823 (p. 178); the village is not in the table of 1831.
Left out, because the book says only that they are private, or names nobody: *Cândeștii de Sus* itself, *Gura Dării de Sus* and *de Jos* (now Vâlcelele and Ulmeni, estate *Buzoianca*, p. 206), *Pietrosul* (p. 391), *Liicești* (now Agudu; called *Leșculeasa* after the owner *Leșchina*, who is in the table of 1831, then *Voineasca*, p. 289), *Lunceni* (p. 263), *Săsenii vechi* (p. 363), *Zorești-Filipeasca* (p. 540), *Cireșeanca* (p. 170), *Nucu* and *Tufele Merei* (p. 319, 364). Parts that are only called by a surname (at Clinciu, Vernești and Brânzeasca) are in the notes, not as owners.
Left out, because no village of 1831 is on them: the estates of the commune Simileasca, *Băncească* (once of the state, p. 30), *Berendeasca-Verguleasa* (once of the state, sold in 645 lots, p. 520), *Simileasca-Banului* (of the state, before of the monastery Banu, p. 458) and *Spătaru* (p. 469). The estates of the commune Tisău, whose village was in plaiul Despre Buzău, are left for the plaiuri.

Plaiul Pârscov (a *plasă* in 1831) was read and compared with the pages on 2027-01-01, by Claude and not by a person.
Three claims are older than 1831: at Pârscov those of 1515 and 1535 (p. 401), and at Măgura that of 1558 (p. 308). *Mântoaia*, who had Pinu, Găvanele, Valea Fântânei, Odăile and Brăești, is only in the notes: the book knows from an act of 1812 what she gave, not when she had them (p. 62).
Left out, because the book says only that they are private, or names nobody: *Gura Văii*, *Scorțoasa* and *Policiori* (p. 409), *Trestia*, *Zapodia* and *Michieia* (p. 502), *Palanga* (p. 372), *Belețeasca* (p. 35), *Sărățelu* of the village Moșești (now Pietraru), *Răteștii de Sus*, and the hotar *Frasinu* at Gura Aninoasei, of several owners; its part *Antoneasca* still has the name of the family Antonescu of 1831 (p. 229).
Left out, because no village of 1831 is on them: *Ruginoasa*, of free peasants (p. 428), *Bădila* and *Băile* (*Blestematele*, *Carp*, p. 24), *Găvanele* and *Stânca Leului* of the state, *Nucu* (*Cantacuzinoaica*, p. 54), *Budești* and *Chiliile*, of free peasants (p. 505). The estate *Schiturile* of 1831, at Scăeni, is not in the book under this name.

Plaiul Slănic (a *plasă* in 1831) was read and compared with the pages on 2027-01-01, by Claude and not by a person. 37 claims on 16 of its 26 estates.
Only the villages that were in Slănic in 1831 were added then; the other communes of the plai in 1892 were in plasa De peste Buzău in 1831, which follows.
Several groups of free peasants of 1892 have the name of a holder of 1831: Tocilă at Băligoși, Ichim at Mânzălești, Mereu at Coca, Beșliu at Mănești. The notes say it; the claims are not joined.
Two claims are of 1643 (p. 524): the monastery Vintilă Vodă got back Izvorul Dulce and Goicelu, which the prince Vintilă gave it. When he gave them the book does not say.
*Left out:* names of parts that are not surely an owner (Cocorăștii-Nicolau and -Mitulescu, Licoi-Periețeni, Vernească, Florească, Bodinești-Iarca, the four parts of Coca-Mereească), and Periețeanu-Buzeu, of whom the book names only an orchard at Beceni (p. 95).
For Gura Dimienii, Liicoi, Valea Părului and Cărpiniștea the book says at most that the estates are private. Pardosul, Slobozia, Valea Șchiopului, Valea Rații, Valea Salciei and Valea Mușcelului are not in it, as far as we found.

Plasa De peste Buzău is of 1831 only: in 1892 its villages were in plaiul Slănic and in plăși Câmpului, Sărata and plaiul Pârscov. What was left of it was read and compared with the pages on 2027-01-02, by Claude and not by a person: 19 claims on 11 estates, besides the 4 claims that came with plasa Câmpului.
Two claims are older than 1831: Clociții was given back to the monastery Vintilă Vodă in 1643 (p. 524), and the Episcopia had Modruzeștii in 1653 (p. 335). The book writes this year as 7162 September.
At Aldeni there is only a local tradition, so it is not a claim: a large part of the land was of one Aldea, then the teacher (*dascăl*) Vasile bought it, and from him comes the other name, Dăscălești (p. 6). The census of 1831 names there polcovnic Manolache Dăscălescu.
Left out, because the book names nobody: *Cernătești*, called also *Petrovicioaia* (p. 155), *Mărăcineni*, *Mătești*, *Căpățânești* and *Potocenii* (p. 312), *Coiteasca* (p. 188), and Săpoca, where it speaks only of the houses of "the owner" (p. 155).
Left out, because they are only names of parts: *Serianu* and *Solomon* at Zărneștii de Câlnău (p. 536), *Canela* and *Paicu* at Ziliștenca (p. 540), *Bagdat* and *Zisuleasa* at Săgeata (p. 433), *Ceuș George* and *Vernească* at Pleșcoi (p. 152), and the four parts of *Pleșești* (p. 403). Canela and Bagdat are holders of 1831 there.
Left out, because it is not sure which estate of 1831 they are: of the state, *Șeineasca* (p. 479), *Scurteasca* (p. 448), *Spiridoneasca* (p. 469) and *Dâmbroca*, called also *Costeasca* (p. 195, 212); once of the state, *Câlnău-Găvanele* and *Gura Câlnăului* (p. 175).
The article on the commune Scurtești says that all its estates were once of the state (p. 448), but those on Băjani, Focșănei and Scurtești do not, and in 1831 they had private owners; so they have no claim of the state.
Băbeni, Racovițeni, Nisipurile and Moșești had passed to the county Râmnicu Sărat (p. 75), so they belong to its dictionary; Murgești and Motohani have no article on an estate in this one, as far as we found.

**Owners of the dictionary who are holders of 1831** (approved by the owner on 2026-12-30). Joined where the estate and the name agree; as doubtful where the office, the spelling or the time leaves room for another person.
Not joined: *Scarlat Bărcănescu* at Sălciile (the son of the owner, says Soare, p. 95), the hatman *M. Filipescu* at Nedelea (1793), the logofăt *Mihail Filipescu* at Bobolia (1834), prince *G. Bibescu* at Ciorani and
*G. Gr. Cantacuzino* (perhaps sons of holders of 1831), *Prințul Știrbei* at Șotrile, and all who have only a surname.
On 2026-12-31 the owner approved three for plasa Sabaru: *Constantin Bălăceanu* at Mogoșești; as doubtful *Vodă Caragea* at Ciorogârla (no given name, but the cneaz Ioan Caragea has Domnești in 1831)
and *Alecu Ghica* at Cornetu (the vornic Alexandru Scarlat Ghica; the estate was chosen partly for the name).
On the same day the owner approved three for plasa Dâmbovița: the trustees of the church *Doamna Bălașa* at Manolache and of *Sf. Spiridon* at Pițigaia, with the monasteries that have the same estates in 1831;
as doubtful the general *Mavru* at Moara Domnească (no given name, but the sovetnic Nicolae Mavru has Găneasa and Șindrilița beside it). Not joined: princess *Pulheria Blaramberg* at Piteasca with Profirita Ghica, the wife of Nicolae Mavros.
On the same day the owner approved two for plasa Mostiștea: the paharnic *Petrache Arion* at Creața about 1809, with the căminar of the same name and estate in 1831; as doubtful *Petrache Merișescu* at Merișeasca about 1832,
with Tache Merișescu at Gagu de Sus. Not joined: *Dimitrie Polizu* at Grecii de Jos (1841) with the căminar Polizache, who has the estate in 1831: he may be a son.
On 2027-01-01 the owner approved one for plasa Câmpului of Buzău: the church *Sf. Niculae* of Brașov at Cacaleții Vechi, with *biserica Șcheilor din Brașov*, which has the same estate in 1831: St. Nicholas is the church of the Șchei.
On the same day the owner approved three for plasa Tohani: *Anica Filipescu* at Glodeanu (1854), with the clucereasa Anica Filipeasca, who has the estate in 1831; the church *Crețulescu* of Bucharest at Crețuleasca;
as doubtful the skete *Cârciu* of the census at Jugureni with the skete Cârnul, because the estate is called Jugureni-Cârnu in 1892. The printed name stays.
On the same day the owner approved two for plasa Sărata: as doubtful, the căminar *Alecu Ghica* of 1831 is the Ghica called *Căciulă Mare*; *Hristodor Filitis*, son of the serdar Iamandi, is one person at Săseni, Liicești, Lipia and Câmpulungeasca,
and as doubtful also at Clinciu, at Zidurile and as the *Hr. Filitis* of Stâlpu.
With plaiul Pârscov the owner approved *Costache Pâcleanu*, son of the vistier Răducan: one person at Brăești and Pâclile, and as doubtful at Băbeni. The dictionary names his house at Brăești (p. 63), together with the free peasants; that claim is not joined.
With plaiul Slănic the owner approved *Iancu*, son of the șetrar Caloianu, *Zmaranda*, widow of Costandin Periețeanu, and the logofăt *Dumitrache Pâcleanu* (doubtful at Coca). General *Mavru*, owner of Mavra, is as doubtful the *Nicolae Mavru* of 1831, as at Afumați. That *Gr. Constantinescu* of Bisoca is *Gr. Monteoru* is only in the notes: he is no holder of 1831.
On 2027-01-02 the owner approved one for plasa De peste Buzău: the hospital *Gârlași*, with *biserica spitalului* of Buzău, which has the same estate at Zărneștii din Slănic in 1831. Not joined: *I. Marghiloman* at Fundeni with Matache Marghiloman, of whom only the surname agrees.

None of the others has been checked yet for access or licence. Moldavia, Transylvania, Bukovina, Bessarabia and Dobrogea need sources of their own.
