import pandas as pd
import requests
from urllib.parse import urljoin
from bs4 import BeautifulSoup as bs
from collections import defaultdict
from urllib3.exceptions import InsecureRequestWarning
import urllib3
import sys

urllib3.disable_warnings(InsecureRequestWarning)


def volby_vysledky(obvod_url: str = "", soubor_s_vysledky: str = ""):
    """
    Funkce stáhne pro zadaný územní celek volební výsledky pro jednotlivé obce.
    Výsledky pak uloží do csv souboru
    """
    # stránka se seznamem všech obcí
    print(f"Stahuji seznam obcí z {obvod_url}...")
    odpoved_html = volby_stahni_vysledky(obvod_url)
    if odpoved_html is None:
        print(f"Url '{obvod_url}' nevraci data, zkontroluj a zadej znova .")
        sys.exit()

    # kontrola zda je zadán csv soubor
    if not soubor_s_vysledky.endswith(".csv"):
        print("Soubor pro uložení výsledků musí být typu .csv .")
        sys.exit()

    # pro každou obec volebniho obvodu zjisti link pod kterým jsou výsledky voleb
    urls = {}
    for a in odpoved_html.find_all("a"):
        href = a.get("href")
        if "vyber" in href and a.text != "X":
            kod_obce = a.text
            full_url = urljoin(obvod_url, href)
            urls[kod_obce] = full_url

    # zpracuj vysledky pro jednotlive obce a ulož do vysledky
    vysledky = volby_zpracuj_obce(urls)

    # Výsledky ulož do souboru
    volby_uloz_vysledky(vysledky, soubor_s_vysledky)


def volby_zpracuj_obce(urls: list) -> defaultdict:
    """
    funkce postupně zpracuje volební výsledky jednotlivých obcí. v parametru urls jsou linky na jednotlivé
    obce. vlolební výsledky jsou pak uloženy kolekce typu defaultdict. Ta je vrácena a použita pro uložení výsledků
    """
    volby_vysledky = defaultdict(list)

    # zpracuj postupne vsechny vysledky obci
    for kod_obce, url_obce in urls.items():
        # pro každou obec stáhni výsledky voleb
        odpoved_html_obec = volby_stahni_vysledky(url_obce)

        volby_vysledky["code"].append(kod_obce)
        nazev_obce = odpoved_html_obec.select_one(
            "#publikace > h3:nth-child(4)"
        ).text.strip()
        nazev_obce = nazev_obce[6:]
        volby_vysledky["location"].append(nazev_obce)
        print(f"Stáhnuty výsledky pro obec : {nazev_obce}")

        volici_v_seznamu = odpoved_html_obec.select_one(
            'td.cislo[data-rel="L1"][headers="sa2"]'
        ).get_text()
        volby_vysledky["registered"].append(volici_v_seznamu)

        vydane_obalky = odpoved_html_obec.select_one(
            'td.cislo[data-rel="L1"][headers="sa3"]'
        ).get_text()
        volby_vysledky["envelopes"].append(vydane_obalky)

        platne_hlasy = odpoved_html_obec.select_one(
            'td.cislo[data-rel="L1"][headers="sa6"]'
        ).get_text()
        volby_vysledky["valid"].append(platne_hlasy)

        # rows = odpoved_html_obec.find_all("tr")
        rows = odpoved_html_obec.select("tr")
        for row in rows:
            strana = row.select_one('td.overflow_name[headers="t1sa1 t1sb2"]')
            hlasy = row.select_one('td.cislo[headers="t1sa2 t1sb3"]')
            if strana is not None and hlasy is not None:
                volby_vysledky[strana.text.replace(" ", "")].append(hlasy.text)

            strana = row.select_one('td.overflow_name[headers="t2sa1 t2sb2"]')
            hlasy = row.select_one('td.cislo[headers="t2sa2 t2sb3"]')
            if strana is not None and hlasy is not None:
                volby_vysledky[strana.text.replace(" ", "")].append(hlasy.text)

    return volby_vysledky


def volby_uloz_vysledky(volby_vysledky: defaultdict, soubor_s_vysledky: str):
    """
    Výsledky uložím pomocí pandas. Nejprve se vytvoří dataframe z defauldict,
    provedu úpravu v datech - odstranění mezer v číslech
    Nakonec dataframe pomocí funkce to_csv uloží výsledky do .csv souboru
    """
    # vytvoreni dataframu z vysledku pro ulozeni do csv
    df = pd.DataFrame(volby_vysledky)

    # Odstraneni mezer v cislech - poctech hlasu
    for column in df.columns:
        if column not in ["code", "location"]:
            df[column] = df[column].str.replace(r"\s+", "", regex=True)

    # uloz do souboru csv
    df.to_csv(soubor_s_vysledky, index=False, encoding="utf-8-sig")
    print(f"Výsledky voleb uloženy do : {soubor_s_vysledky}")


def volby_stahni_vysledky(url: str) -> bs.BeautifulSoup:
    """
    funkce stáhne danou stránku a vrátí html
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Opera/100.0"
    }
    try:
        # odeslání požadavku GET
        odpoved = requests.get(url, headers=headers, verify=False)
    except Exception as exc:
        print("Request error :", exc)
        return None

    if odpoved.ok:
        return bs(odpoved.text, features="html.parser")
    else:
        return None


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(
            "Je potřeba zadat dva parametry. První parameter : url územního celku, druhý : název souboru pro uložení výsledků."
        )
        sys.exit()

    url = sys.argv[1]
    file_name = sys.argv[2]
    volby_vysledky(url, file_name)

    sys.exit()
