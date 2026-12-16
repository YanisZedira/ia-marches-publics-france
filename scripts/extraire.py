"""Extrait du BOAMP (API open data de la DILA) les avis de marché dont l'objet
mentionne l'intelligence artificielle, du 1er janvier au 15 décembre de chaque
année, puis retire les doublons (même acheteur, même objet).

Usage : python scripts/extraire.py  ->  data/ia-marches-publics-2023-2026.csv
"""
import csv, json, re, unicodedata, urllib.parse, urllib.request

API = "https://boamp-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/boamp/records?"
FILTRE_IA = ('(search(objet,"intelligence artificielle") OR objet like "% IA %" OR objet like "%(IA)%" '
             'OR objet like "IA %" OR objet like "% IA" OR search(objet,"chatbot") '
             'OR search(objet,"agent conversationnel") OR search(objet,"IA générative") '
             'OR search(objet,"machine learning"))')


def norm(s):
    return unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()


def categorie(objet):
    o = norm(objet)
    if re.search(r"format|campus|sensibilis|fresque", o): return "formation"
    if re.search(r"etude|conseil|assistance|accompagnement|amo|diagnostic|strategie|plan d.actions|schema directeur|evaluation|mesure|prospective|expertise", o): return "etudes_conseil"
    if re.search(r"chatbot|conversationnel|generative|rag|llm|agent", o): return "ia_generative_chatbot"
    if re.search(r"video|capteur|detection|camera|feux|surveillance|imag", o): return "vision_capteurs"
    return "solutions_logiciels"


def type_acheteur(nom):
    a = norm(nom)
    if re.search(r"commune|ville|mairie|metropole|agglo|departement|region|cd |conseil dep|syndicat intercom|collectivite|ept |territorial|grand paris|cc |communaute", a): return "Collectivités"
    if re.search(r"resah|caih|chu|hopital|sante|hospital|ars", a): return "Santé"
    if re.search(r"universite|neoma|ecole|campus|enseignement", a): return "Enseignement supérieur"
    if re.search(r"opco|carif|cnfpt|ad normandie|cci|chambre", a): return "Formation, emploi, économie"
    return "État et opérateurs"


def main():
    vus, lignes = set(), []
    for annee in range(2023, 2027):
        where = f"dateparution>='{annee}-01-01' AND dateparution<='{annee}-12-15' AND nature='APPEL_OFFRE' AND {FILTRE_IA}"
        offset = 0
        while True:
            params = dict(where=where, limit=100, offset=offset, order_by="dateparution",
                          select="objet,nomacheteur,dateparution,code_departement,procedure_libelle,donnees")
            res = json.load(urllib.request.urlopen(API + urllib.parse.urlencode(params), timeout=90))["results"]
            for r in res:
                cle = (norm(r["nomacheteur"])[:30], norm(r["objet"])[:60])
                if cle in vus: continue
                vus.add(cle)
                m = re.findall(r"EstimatedOverallContractAmount[^0-9]{0,60}?([0-9]{4,}(?:\.[0-9]+)?)", r.get("donnees") or "")
                lignes.append([r["dateparution"], r["nomacheteur"], type_acheteur(r["nomacheteur"]),
                               r["objet"].replace("\n", " "), categorie(r["objet"]),
                               (r.get("code_departement") or [""])[0], r["procedure_libelle"],
                               int(float(m[0])) if m else ""])
            offset += 100
            if len(res) < 100: break
    with open("data/ia-marches-publics-2023-2026.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["date_parution", "acheteur", "type_acheteur", "objet", "categorie", "departement", "procedure", "montant_estime_HT"])
        w.writerows(lignes)
    print(len(lignes), "consultations")


if __name__ == "__main__":
    main()
