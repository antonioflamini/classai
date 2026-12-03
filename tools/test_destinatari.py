#!/usr/bin/env python3
"""Prova del riconoscimento dei destinatari: python tools/test_destinatari.py
Gli stessi casi (CASI) si possono provare nell'app: rilevanza(testo, classe, indirizzo, {soloTitolo, ali})."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from digest import destinatari

# (testo, classe, indirizzo, alias, solo_titolo, tip, atteso)
CASI = [
    ("Partecipazione alla Gara PIZZA DOC SCHOOL. Si comunica che gli alunni delle classi 3F – 4E – 4F parteciperanno alla gara.", "3AS", "", [], False, None, "altre"),
    ("Uscita didattica a Roma classe 1AS – giovedì 12 novembre 2026", "3AS", "", [], True, None, "altre"),
    ("Avvio attività di FSL Formazione-Scuola Lavoro classi 4AC-4AR-4B-4C-4E-4F", "3AS", "", [], True, None, "altre"),
    ("Uscita didattica al cinema giovedì 12 novembre 2026 – classi Quarte e Quinte", "3AS", "", [], True, None, "altre"),
    ("Uscita didattica al cinema giovedì 12 novembre 2026 – classi Quarte e Quinte", "4AS", "", [], True, None, "anno"),
    ("Agli alunni delle classi terze e alle loro famiglie. Oggetto: incontro di orientamento.", "3AS", "", [], False, None, "anno"),
    ("Alle classi terze sez. A e B. Oggetto: visita guidata.", "3AS", "", [], False, None, "altre"),
    ("Alle classi terze sez. A e B. Oggetto: visita guidata.", "3B", "", [], False, None, "mia"),
    ("Destinatari: classi 3AS, 3BS e 4AS. Oggetto: tirocinio.", "3AS", "", [], False, None, "mia"),
    ("Agli studenti della 3^A S.S. e ai genitori.", "3AS", "", ["3^A S.S."], False, None, "mia"),
    ("Agli studenti della 3^A e ai genitori.", "3AS", "", [], False, None, "altre"),
    ("Si comunica a tutte le classi, ad eccezione delle classi quinte, che le lezioni termineranno alle 12.", "3AS", "", [], False, None, "tutti"),
    ("Si comunica a tutte le classi, ad eccezione delle classi quinte, che le lezioni termineranno alle 12.", "5A", "", [], False, None, "altre"),
    ("Prove Invalsi a.s. 2026-2027", "3AS", "", [], True, None, "verifica"),
    ("Sciopero del giorno 30 ottobre 2026", "3AS", "", [], True, None, "tutti"),
    ("Corso di primo soccorso per gli studenti del triennio.", "3AS", "", [], False, None, "anno"),
    ("Corso di primo soccorso per gli studenti del biennio.", "3AS", "", [], False, None, "altre"),
    ("Partecipano le classi III A e III AS.", "3AS", "", [], False, None, "mia"),
    ("Verifica della documentazione FSL_PCTO delle classi 4AM-4AS-4BS", "4AS", "", [], True, ["Docenti"], "staff"),
    ("Gli alunni delle classi 3AS e 3BS dell'indirizzo Enogastronomia parteciperanno.", "3AS", "Operatore socio sanitario", [], False, None, "mia"),
    ("Sono coinvolte le classi terze dell'indirizzo Enogastronomia e ospitalità alberghiera.", "3AS", "Operatore socio sanitario", [], False, None, "altre"),
    ("Si comunica alle famiglie che il consiglio di classe del 12 novembre è rinviato. Le famiglie potranno partecipare.", "3AS", "", [], False, None, "tutti"),
    ("Prot. n. 1234/A del 3/11/2026. Alle classi 2^ e 3^ dell'istituto.", "3AS", "", [], False, None, "anno"),
    ("Le classi terze OSS svolgeranno il tirocinio.", "3AS", "", [], False, None, "anno"),
    ("Alla classe 3A.", "3AS", "", [], False, None, "altre"),
    ("Gli studenti delle classi 1AS, 2AS, 3AS, 4AS e 5AS sono convocati in aula magna.", "3AS", "", [], False, None, "mia"),
    # casi reali che avevano ingannato le regole ("Selezione" contiene "elezion", "Comunicazione" contiene "comunica")
    ("Erasmus+ Group Mobility – Selezione n. 12 studenti per mobilità di gruppo", "3AS", "", [], True, None, "verifica"),
    ("Comunicazione esami di certificazione LanguageCert – 24 novembre", "3AS", "", [], True, None, "verifica"),
    ("Assemblea degli studenti – 17 dicembre 2026", "3AS", "", [], True, None, "tutti"),
    ("Assemblea d'istituto del mese di gennaio", "3AS", "", [], True, None, "tutti"),
]

if __name__ == "__main__":
    if "--json" in sys.argv: print(json.dumps(CASI, ensure_ascii=False)); sys.exit()
    ko = 0
    for tx, cl, ind, ali, tit, tip, exp in CASI:
        it = {"title": "", "text": tx, "status": "titolo" if tit else "ok", "type": "pagina", "tip": tip}
        if tit: it = {"title": tx, "text": tx, "status": "titolo", "type": "pdf", "tip": tip}
        r = destinatari(it, {"classe": cl, "indirizzo": ind, "alias": ali})
        ok = r["v"] == exp; ko += not ok
        print(("✔" if ok else "✖"), cl, f"atteso {exp}, ottenuto {r['v']}:", r["why"], "|", r.get("prova", ""), "\n   ", tx[:90])
    print(f"\n{len(CASI) - ko}/{len(CASI)} corretti"); sys.exit(1 if ko else 0)
