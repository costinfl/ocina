// The status page: the steps of PLAN.md, phases 1 to 3, in the same order (tests/status.test.mjs), and its strings in the 8 languages.
// The steps are in Romanian and English; the other languages show the English ones.
export const NEXT = "dictionary";                          // the id of the step that is next, or in progress
export const PHASES = [
  { ro: "Catagrafia din 1831", en: "The census of 1831", steps: [
    { done: true, ro: "Tabelele citite și satele căutate pe hartă", en: "The tables read, and the villages looked for on the map" },
    { done: true, ro: "Hotărât ce se poate publica: tot tabelul", en: "Decided what may be published: the whole table" },
    { done: true, ro: "Din tabel, moșii și afirmații cu sursă, verificate prin teste", en: "From the table to estates and statements with a source, checked by tests" },
    { done: true, ro: "Felul deținătorului, citit din vorbele sursei", en: "The kind of holder, read from the words of the source" },
    { done: true, ro: "Harta colorată după felul deținătorului și fișa fiecărui sat", en: "The map coloured by kind of holder, and a card for each village" },
    { done: true, ro: "Deținătorii citiți diferit, comparați cu pagina cărții", en: "The holders that were read in two ways, compared with the page of the book" },
    { done: true, ro: "243 de rânduri cu punctuație îndoielnică, comparate cu pagina", en: "243 rows with doubtful punctuation, compared with the page" },
    { done: true, ro: "Două rânduri lipsă, adăugate", en: "Two missing rows added" },
    { done: true, ro: "260 de nume de moșii, comparate cu pagina", en: "260 names of estates, compared with the page" },
    { done: true, ro: "Site-ul pus online", en: "The site put online" },
    { ro: "Traducerile citite de vorbitori ai limbilor", en: "The translations read by speakers of the languages" }] },
  { ro: "Deținătorii", en: "The holders", steps: [
    { done: true, ro: "Deținătorii unui rând despărțiți, cu rang și rudenie", en: "The holders of a row split, with rank and relation" },
    { done: true, ro: "80 de despărțiri nesigure, privite una câte una", en: "80 doubtful splits, looked at one by one" },
    { done: true, ro: "Aceeași mănăstire, legată de la un sat la altul", en: "The same monastery, joined from village to village" },
    { done: true, ro: "Aceeași persoană, legată de la un sat la altul", en: "The same person, joined from village to village" },
    { done: true, ro: "Legăturile nesigure, marcate ca atare", en: "The doubtful joins, marked as such" },
    { done: true, ro: "Rudele din familia Ghica", en: "The relatives in the Ghica family" },
    { ro: "Rudele din alte familii, fiecare legătură cu sursa ei", en: "The relatives in other families, each relation with its source" },
    { done: true, ro: "Pagina unui deținător, cu moșiile lui pe hartă", en: "The page of a holder, with its estates on the map" }] },
  { ro: "Înainte și după 1831", en: "Before and after 1831", steps: [
    { done: true, ro: "Primul sat urmărit în timp: Sălciile, în Prahova", en: "The first village followed over time: Sălciile, in Prahova" },
    { ro: "Înainte de 1831: acte de vânzare și de moștenire", en: "Before 1831: documents of sale and inheritance" },
    { ro: "Catagrafiile din 1838, 1845 și 1854", en: "The censuses of 1838, 1845 and 1854" },
    { ro: "1863: secularizarea averilor mănăstirești", en: "1863: the secularisation of monastery land" },
    { ro: "1864: legea rurală", en: "1864: the rural law" },
    { id: "dictionary", ro: "În jur de 1900: proprietarii numiți în dicționarele geografice ale județelor (Prahova și Ilfov sunt gata; în lucru: Buzău, unde plășile Câmpului, Tohani, Sărata și De peste Buzău și plaiurile Pârscov și Slănic sunt gata și rămâne plaiul Buzău; urmează celelalte județe)", en: "About 1900: the owners named in the geographical dictionaries of the counties (Prahova and Ilfov are done; in progress: Buzău, where the districts Câmpului, Tohani, Sărata, De peste Buzău, Pârscov and Slănic are done and the plai Buzău is left; the other counties follow)" },
    { ro: "1921, 1945 și 1949: exproprierile", en: "1921, 1945 and 1949: the expropriations" },
    { ro: "Moldova", en: "Moldavia" },
    { ro: "Transilvania, Bucovina, Basarabia și Dobrogea", en: "Transylvania, Bukovina, Bessarabia and Dobrogea" }] },
];
/** Steps done, and all steps. */
export const count = (steps) => [steps.filter((s) => s.done).length, steps.length];

export const STRINGS = {
  ro: { title: "Stadiul lucrării", back: "Înapoi la hartă", overall: "În total", steps: "{n} din {all} pași", unequal: "Pașii nu sunt la fel de mari: cei rămași cer surse noi și pot dura mai mult.", next: "Urmează", underway: "În lucru.", done: "Făcut", left: "De făcut",
    numbers: "Catagrafia din 1831 în cifre", rows: "Rânduri publicate", points: "Sate cu punct pe hartă", churches: "Mențiuni de mănăstiri și biserici legate", people: "Mențiuni de persoane legate", evidence: "Persoanele sunt legate numai cu dovezi; un nume singur nu ajunge, așa că multe rămân separate.", unsure: "Rânduri în care sursa însăși lasă o îndoială despre deținători", of: "{n} din {all}", error: "Cifrele nu au putut fi încărcate." },
  hu: { title: "A munka állása", back: "Vissza a térképhez", overall: "Összesen", steps: "{n} / {all} lépés", unequal: "A lépések nem egyforma nagyok: a hátralévőkhöz új források kellenek, és tovább tarthatnak.", next: "Következik", underway: "Folyamatban.", done: "Kész", left: "Hátravan",
    numbers: "Az 1831-es összeírás számokban", rows: "Közzétett sorok", points: "Falvak ponttal a térképen", churches: "Összekapcsolt kolostor- és templomemlítések", people: "Összekapcsolt személyemlítések", evidence: "Személyeket csak bizonyíték alapján kapcsolunk össze; egy név önmagában nem elég, ezért sok külön marad.", unsure: "Sorok, ahol maga a forrás hagy kétséget a birtokosokról", of: "{n} / {all}", error: "A számok nem tölthetők be." },
  de: { title: "Stand der Arbeit", back: "Zurück zur Karte", overall: "Insgesamt", steps: "{n} von {all} Schritten", unequal: "Die Schritte sind nicht gleich groß: Die übrigen brauchen neue Quellen und können länger dauern.", next: "Als Nächstes", underway: "In Arbeit.", done: "Erledigt", left: "Offen",
    numbers: "Die Erhebung von 1831 in Zahlen", rows: "Veröffentlichte Zeilen", points: "Dörfer mit Punkt auf der Karte", churches: "Verknüpfte Nennungen von Klöstern und Kirchen", people: "Verknüpfte Nennungen von Personen", evidence: "Personen werden nur mit Belegen verknüpft; ein Name allein genügt nicht, daher bleiben viele getrennt.", unsure: "Zeilen, in denen die Quelle selbst einen Zweifel über die Inhaber lässt", of: "{n} von {all}", error: "Die Zahlen konnten nicht geladen werden." },
  en: { title: "Status of the work", back: "Back to the map", overall: "Overall", steps: "{n} of {all} steps", unequal: "The steps are not equal in size: those that are left need new sources and can take longer.", next: "Next", underway: "In progress.", done: "Done", left: "Left to do",
    numbers: "The census of 1831 in numbers", rows: "Rows published", points: "Villages with a point on the map", churches: "Mentions of monasteries and churches joined", people: "Mentions of people joined", evidence: "People are joined only with evidence; a name alone is not enough, so many stay apart.", unsure: "Rows where the source itself leaves a doubt about the holders", of: "{n} of {all}", error: "The numbers could not be loaded." },
  tr: { title: "Çalışmanın durumu", back: "Haritaya dön", overall: "Toplam", steps: "{all} adımdan {n} tanesi", unequal: "Adımlar eşit büyüklükte değil: kalanlar yeni kaynaklar gerektiriyor ve daha uzun sürebilir.", next: "Sıradaki", underway: "Devam ediyor.", done: "Yapıldı", left: "Yapılacak",
    numbers: "Sayılarla 1831 sayımı", rows: "Yayımlanan satırlar", points: "Haritada noktası olan köyler", churches: "Bağlanan manastır ve kilise kayıtları", people: "Bağlanan kişi kayıtları", evidence: "Kişiler yalnızca kanıtla bağlanır; tek başına bir ad yetmez, bu yüzden çoğu ayrı kalır.", unsure: "Kaynağın kendisinin sahipler hakkında şüphe bıraktığı satırlar", of: "{n} / {all}", error: "Sayılar yüklenemedi." },
  crh: { title: "İşniñ alı", back: "Haritağa qaytmaq", overall: "Episi", steps: "{all} adımdan {n}", unequal: "Adımlar bir büyüklikte degil: qalğanlarına yañı menbalar kerek, olar daa çoq vaqıt alıp ola.", next: "Soñraki", underway: "Yapılmaqta.", done: "Yapıldı", left: "Yapılacaq",
    numbers: "1831 senesiniñ cedveli sayılarda", rows: "Derc etilgen satırlar", points: "Haritada noqtası olğan köyler", churches: "Bağlanğan monastır ve kilse qaydları", people: "Bağlanğan insan qaydları", evidence: "İnsanlar tek delilnen bağlana; yalıñız ad yetmey, onıñ içün çoqusı ayrı qala.", unsure: "Menbanıñ özü saipler aqqında şübe qaldırğan satırlar", of: "{n} / {all}", error: "Sayılar yüklenip olmadı." },
  rom: { title: "Sar džal e buti", back: "Palpale kaj màpa", overall: "Sa khetane", steps: "{n} andar {all} pasurǎ", unequal: "E pasurǎ naj sa jekh bare: kodola so ačhile mangen neve xainga thaj šaj te len maj but vaxt.", next: "Akana avel", underway: "Kerel pes akana.", done: "Kerdo", left: "Te kerel pes",
    numbers: "O ginavipe andar o 1831 ande numerurǎ", rows: "Rèndura publikuime", points: "Gava kaj si len pùnkto pe màpa", churches: "Phandle anava monastirenqe thaj khangerǎnqe", people: "Phandle anava manušenqe", evidence: "E manuša phanden pes numaj le dokumentosa; jekh anav korkoro na dosta, vaš kodo but ačhen ulavde.", unsure: "Rèndura kaj e xaing korkori naj sigurno pala e xulaja", of: "{n} andar {all}", error: "E numerurǎ našti ladile pes." },
  he: { title: "מצב העבודה", back: "חזרה למפה", overall: "בסך הכול", steps: "{n} מתוך {all} שלבים", unequal: "השלבים אינם שווים בגודלם: אלה שנותרו דורשים מקורות חדשים ועשויים להימשך זמן רב יותר.", next: "השלב הבא", underway: "בעבודה.", done: "בוצע", left: "נותר לעשות",
    numbers: "מפקד 1831 במספרים", rows: "שורות שפורסמו", points: "כפרים עם נקודה במפה", churches: "אזכורי מנזרים וכנסיות שקושרו", people: "אזכורי אנשים שקושרו", evidence: "אנשים מקושרים רק על סמך ראיות; שם לבדו אינו מספיק, ולכן רבים נשארים נפרדים.", unsure: "שורות שבהן המקור עצמו מותיר ספק לגבי המחזיקים", of: "{n} מתוך {all}", error: "לא ניתן לטעון את המספרים." },
};
