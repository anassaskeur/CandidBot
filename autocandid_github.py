"""
AutoCandid SCRAPER v8 — Anass ASKEUR — ESIEE-IT
Optimisé Anti-Bot : 4 recherches larges pour Selenium, LBA réparé.
"""

import requests
import json
import os
import time
from datetime import datetime

# ─── CONFIG ───────────────────────────────────────────────────────────────────
FT_CLIENT_ID     = "TON_CLIENT_ID_FRANCE_TRAVAIL_ICI"
FT_CLIENT_SECRET = "TON_CLIENT_SECRET_FRANCE_TRAVAIL_ICI"
ADZUNA_APP_ID    = "TON_APP_ID_ADZUNA_ICI"
ADZUNA_APP_KEY   = "TA_CLE_API_ADZUNA_ICI"

# ─── FICHIERS ─────────────────────────────────────────────────────────────────
DOSSIER   = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(DOSSIER, "offres_data.json")
HTML_FILE = os.path.join(DOSSIER, "mes_offres.html")

# ─── 83 MOTS CLÉS (Pour FT, Adzuna, Remotive) ─────────────────────────────────
MOTS_CLES = [
    ("cybersécurité alternance", "cyber"), ("cyber sécurité alternance", "cyber"),
    ("securite informatique alternance", "cyber"), ("SOC analyste alternance", "cyber"),
    ("analyste sécurité alternance", "cyber"), ("pentest alternance", "cyber"),
    ("test intrusion alternance", "cyber"), ("sécurisation réseau alternance", "cyber"),
    ("administrateur réseau sécurité alternance", "cyber"), ("ingénieur sécurité alternance", "cyber"),
    ("SIEM alternance", "cyber"), ("sécurité cloud alternance", "cyber"),
    ("sécurité Azure alternance", "cyber"), ("sécurité AWS alternance", "cyber"),
    ("risk manager cyber alternance", "cyber"), ("gouvernance sécurité alternance", "cyber"),
    ("ISO 27001 alternance", "cyber"), ("firewall alternance", "cyber"),
    ("sécurité applicative alternance", "cyber"), ("Blue Team alternance", "cyber"),
    ("Red Team alternance", "cyber"), ("forensic numérique alternance", "cyber"),
    ("RSSI alternance", "cyber"), ("conformité RGPD sécurité alternance", "cyber"),
    ("sécurité systèmes industriels alternance", "cyber"), ("cryptographie alternance", "cyber"),
    ("vulnerability management alternance", "cyber"), ("DevSecOps alternance", "cyber"),
    ("threat intelligence alternance", "cyber"), ("IAM identités alternance", "cyber"),
    ("Zero Trust alternance", "cyber"), ("audit sécurité alternance", "cyber"),
    ("sécurité mobile alternance", "cyber"), ("EDR NDR sécurité alternance", "cyber"),
    ("PKI certificats alternance", "cyber"), ("sécurité OT alternance", "cyber"),
    ("CISO assistant alternance", "cyber"), ("sécurité embarquée alternance", "cyber"),
    ("sécurité télécoms alternance", "cyber"), ("SOC SIEM incident alternance", "cyber"),
    ("data science alternance", "ia"), ("machine learning alternance", "ia"),
    ("intelligence artificielle alternance", "ia"), ("data engineer alternance", "ia"),
    ("data analyst alternance", "ia"), ("data scientist alternance", "ia"),
    ("deep learning alternance", "ia"), ("NLP traitement langage alternance", "ia"),
    ("business intelligence alternance", "ia"), ("développeur Python data alternance", "ia"),
    ("MLOps alternance", "ia"), ("computer vision alternance", "ia"),
    ("big data alternance", "ia"), ("Power BI alternance", "ia"),
    ("Tableau analytique alternance", "ia"), ("statisticien data alternance", "ia"),
    ("ingénieur IA alternance", "ia"), ("modèle prédictif alternance", "ia"),
    ("cloud data AWS alternance", "ia"), ("Azure data alternance", "ia"),
    ("Google Cloud data alternance", "ia"), ("développeur Python IA alternance", "ia"),
    ("algorithme optimisation alternance", "ia"), ("data warehouse alternance", "ia"),
    ("ETL pipeline données alternance", "ia"), ("analytique marketing data alternance", "ia"),
    ("recommandation IA alternance", "ia"), ("Spark Hadoop alternance", "ia"),
    ("LLM génératif alternance", "ia"), ("prompt engineering alternance", "ia"),
    ("RAG IA alternance", "ia"), ("IA générative alternance", "ia"),
    ("DataOps alternance", "ia"), ("Databricks alternance", "ia"),
    ("Snowflake data alternance", "ia"), ("ingénieur données alternance", "ia"),
    ("analyse prédictive alternance", "ia"), ("vision par ordinateur alternance", "ia"),
    ("TensorFlow PyTorch alternance", "ia"), ("IA embarquée alternance", "ia"),
    ("data lake alternance", "ia"), ("Scikit-Learn Python alternance", "ia"),
    ("robotique IA alternance", "ia"),
]

MOTS_FT = [(f"alternance {m.replace(' alternance','')}", t) for m, t in MOTS_CLES]

# ─── DRIVER NAVIGATEUR VISIBLE ────────────────────────────────────────────────
def get_driver():
    from selenium import webdriver
    from selenium.webdriver.edge.options import Options

    options = Options()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
    options.add_experimental_option("useAutomationExtension", False)
    options.add_argument("--window-size=1280,800")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

    driver = webdriver.Edge(options=options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    return driver

# ─── FRANCE TRAVAIL ───────────────────────────────────────────────────────────
def get_token_ft():
    try:
        r = requests.post(
            "https://entreprise.francetravail.fr/connexion/oauth2/access_token?realm=%2Fpartenaire",
            data={
                "grant_type": "client_credentials",
                "client_id": FT_CLIENT_ID,
                "client_secret": FT_CLIENT_SECRET,
                "scope": "api_offresdemploiv2 o2dsoffre"
            }, timeout=15
        )
        return r.json().get("access_token")
    except:
        return None

def scraper_france_travail():
    offres = []
    token = get_token_ft()
    if not token:
        return offres
    headers = {"Authorization": f"Bearer {token}"}
    for idx, (mot, type_offre) in enumerate(MOTS_FT):
        print(f"  [{idx+1}/{len(MOTS_FT)}] {mot}...", end=" ", flush=True)
        try:
            r = requests.get(
                "https://api.francetravail.io/partenaire/offresdemploi/v2/offres/search",
                headers=headers, params={"motsCles": mot, "range": "0-14"}, timeout=15
            )
            if r.status_code in (200, 206):
                resultats = r.json().get("resultats", [])
                for o in resultats:
                    entreprise = o.get("entreprise", {}).get("nom", "")
                    if entreprise:
                        offres.append({
                            "id": "ft_" + o.get("id", ""), "source": "FranceTravail",
                            "titre": o.get("intitule", ""), "entreprise": entreprise,
                            "lieu": o.get("lieuTravail", {}).get("libelle", ""),
                            "lien": o.get("origineOffre", {}).get("urlOrigine", ""),
                            "type": type_offre, "date_scrape": datetime.now().strftime("%d/%m/%Y"),
                            "statut": "À postuler", "nouveau": True
                        })
                print(f"{len(resultats)} offres")
            else:
                print("0 offres")
            time.sleep(0.3)
        except:
            print("erreur")
    return offres

# ─── LA BONNE ALTERNANCE ──────────────────────────────────────────────────────
def scraper_lba():
    offres = []
    print("  [1/1] Recherche générale IT / Data / Cyber...", end=" ", flush=True)
    try:
        codes_rome = "M1801,M1802,M1803,M1804,M1805,M1806"
        r = requests.get(
            "https://labonnealternance.apprentissage.beta.gouv.fr/api/v1/jobs",
            params={
                "caller": "contact@autocandid.fr", 
                "longitude": "2.347",
                "latitude": "48.859", 
                "radius": "100", 
                "romes": codes_rome, 
                "jobLimit": "50" 
            }, timeout=15
        )
        count = 0
        if r.status_code == 200:
            data = r.json()
            for key in ["lbaCompanies", "peJobs", "partnerJobs", "matchas"]:
                items = data.get(key, {})
                if isinstance(items, dict): items = items.get("results", [])
                elif not isinstance(items, list): items = []

                for o in items:
                    entreprise = (o.get("company") or {}).get("name", o.get("name", ""))
                    lieu = (o.get("place") or {}).get("city", "France")
                    lien = o.get("url", o.get("apply_url", ""))
                    titre = o.get("title", "Alternance IT / Data")
                    titre_min = titre.lower()
                    type_offre = "cyber" if "cyber" in titre_min or "sécurité" in titre_min or "soc" in titre_min else "ia"
                    
                    if entreprise and lien:
                        uid = f"lba_{entreprise[:12]}_{titre[:10]}".replace(" ", "_")
                        offres.append({
                            "id": uid, "source": "LaBonneAlternance", "titre": titre,
                            "entreprise": entreprise, "lieu": lieu, "lien": lien,
                            "type": type_offre, "date_scrape": datetime.now().strftime("%d/%m/%Y"),
                            "statut": "À postuler", "nouveau": True
                        })
                        count += 1
            print(f"✅ {count} offres trouvées !")
        else:
            print(f"⚠ Erreur API ({r.status_code})")
    except Exception as e:
        print(f"erreur: {e}")
    return offres

# ─── ADZUNA ───────────────────────────────────────────────────────────────────
def scraper_adzuna():
    offres = []
    for idx, (mot, type_offre) in enumerate(MOTS_CLES):
        print(f"  [{idx+1}/{len(MOTS_CLES)}] {mot}...", end=" ", flush=True)
        try:
            r = requests.get(
                "https://api.adzuna.com/v1/api/jobs/fr/search/1",
                params={"app_id": ADZUNA_APP_ID, "app_key": ADZUNA_APP_KEY, "what": mot, "results_per_page": 15}, timeout=15
            )
            if r.status_code == 200:
                resultats = r.json().get("results", [])
                for o in resultats:
                    offres.append({
                        "id": "adz_" + str(o.get("id", mot[:8] + str(idx))), "source": "Adzuna",
                        "titre": o.get("title", ""), "entreprise": o.get("company", {}).get("display_name", "N/A"),
                        "lieu": o.get("location", {}).get("display_name", "France"),
                        "lien": o.get("redirect_url", ""), "type": type_offre,
                        "date_scrape": datetime.now().strftime("%d/%m/%Y"), "statut": "À postuler", "nouveau": True
                    })
                print(f"{len(resultats)} offres")
            else:
                print("0 offres")
            time.sleep(0.5)
        except:
            print("erreur")
    return offres

# ─── REMOTIVE ─────────────────────────────────────────────────────────────────
def scraper_remotive():
    offres = []
    categories = [("data", "ia"), ("machine-learning", "ia"), ("data-science", "ia"), ("security", "cyber"), ("devops", "cyber")]
    print("  Remotive...", end=" ", flush=True)
    count = 0
    for cat, type_offre in categories:
        try:
            r = requests.get("https://remotive.com/api/remote-jobs", params={"category": cat, "limit": 20}, timeout=15)
            if r.status_code == 200:
                for o in r.json().get("jobs", []):
                    offres.append({
                        "id": "rem_" + str(o.get("id", "")), "source": "Remotive",
                        "titre": o.get("title", ""), "entreprise": o.get("company_name", ""),
                        "lieu": "Remote", "lien": o.get("url", ""), "type": type_offre,
                        "date_scrape": datetime.now().strftime("%d/%m/%Y"), "statut": "À postuler", "nouveau": True
                    })
                    count += 1
            time.sleep(0.5)
        except:
            pass
    print(f"{count} offres")
    return offres

# ─── SELENIUM — WTTJ (SCROLL + BULLDOZER) ─────────────────────────────────────
def scraper_selenium_wttj():
    offres = []
    try:
        from selenium.webdriver.common.by import By
        print("  🌐 Ouverture Navigateur pour WTTJ...")
        driver = get_driver()

        mots_wttj = [
            ("cybersécurité alternance", "cyber"), ("sécurité informatique", "cyber"),
            ("data alternance", "ia"), ("intelligence artificielle", "ia")
        ]

        for idx, (mot, type_offre) in enumerate(mots_wttj):
            print(f"  [{idx+1}/{len(mots_wttj)}] WTTJ: {mot}...", end=" ", flush=True)
            try:
                driver.get(f"https://www.welcometothejungle.com/fr/jobs?query={mot.replace(' ','+')}&aroundQuery=France")
                time.sleep(6) 

                try:
                    driver.find_element(By.CSS_SELECTOR, "#axeptio_btn_acceptAll, [data-testid='cookie-accept']").click()
                    time.sleep(1)
                except: pass

                for _ in range(4):
                    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                    time.sleep(2)

                liens_offres = driver.find_elements(By.CSS_SELECTOR, "a[href*='/jobs/']")
                count = 0
                liens_vus = set()

                for lien_el in liens_offres:
                    if count >= 100: break 
                    try:
                        lien = lien_el.get_attribute("href")
                        if lien in liens_vus: continue
                        
                        texte_lien = lien_el.text.strip()
                        if not texte_lien: continue 
                        
                        liens_vus.add(lien)
                        lignes = texte_lien.split('\n')
                        titre = lignes[0] if len(lignes) > 0 else "Offre WTTJ"
                        entreprise = lignes[1] if len(lignes) > 1 else "Voir WTTJ"
                        
                        if len(titre) > 3:
                            uid = f"wttj_{titre[:15]}_{entreprise[:8]}".replace(" ", "_")
                            offres.append({
                                "id": uid, "source": "WelcomeToTheJungle", "titre": titre,
                                "entreprise": entreprise, "lieu": "France", "lien": lien,
                                "type": type_offre, "date_scrape": datetime.now().strftime("%d/%m/%Y"),
                                "statut": "À postuler", "nouveau": True
                            })
                            count += 1
                    except: continue
                print(f"{count} offres")
                time.sleep(2)
            except Exception as e:
                print("erreur")
        driver.quit()
    except Exception as e:
        print(f"\n  ⚠ WTTJ erreur critique")
    return offres

# ─── SELENIUM — HelloWork (SCROLL + BULLDOZER) ────────────────────────────────
def scraper_selenium_hellowork():
    offres = []
    try:
        from selenium.webdriver.common.by import By
        print("  🌐 Ouverture Navigateur pour HelloWork...")
        driver = get_driver()

        mots_hw = [
            ("cybersécurité", "cyber"), ("sécurité", "cyber"),
            ("data", "ia"), ("intelligence artificielle", "ia")
        ]

        for idx, (mot, type_offre) in enumerate(mots_hw):
            print(f"  [{idx+1}/{len(mots_hw)}] HelloWork: {mot}...", end=" ", flush=True)
            try:
                driver.get(f"https://www.hellowork.com/fr-fr/emploi/recherche.html?k={mot.replace(' ','+')}&c=Alternance")
                time.sleep(5)

                try:
                    driver.find_element(By.CSS_SELECTOR, "#onetrust-accept-btn-handler, [class*='cookie'] button").click()
                    time.sleep(1)
                except: pass

                for _ in range(3):
                    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                    time.sleep(2)

                cards = driver.find_elements(By.CSS_SELECTOR, "li, article, div[class*='job-card']")
                count = 0
                liens_vus = set()

                for card in cards: 
                    if count >= 100: break 
                    try:
                        texte_complet = card.text.strip()
                        if not texte_complet: continue
                        
                        lien_el = card.find_element(By.CSS_SELECTOR, "a")
                        lien = lien_el.get_attribute("href") or ""
                        
                        if not lien or lien in liens_vus or "recherche.html" in lien: continue
                        if not lien.startswith("http"): lien = "https://www.hellowork.com" + lien
                        
                        liens_vus.add(lien)
                        
                        lignes = texte_complet.split('\n')
                        titre = lignes[0] if len(lignes) > 0 else "Offre HelloWork"
                        entreprise = lignes[1] if len(lignes) > 1 else "Voir HelloWork"
                        
                        if len(titre) > 3:
                            uid = f"hw_{titre[:15]}_{entreprise[:8]}".replace(" ", "_")
                            offres.append({
                                "id": uid, "source": "HelloWork", "titre": titre,
                                "entreprise": entreprise, "lieu": "France", "lien": lien,
                                "type": type_offre, "date_scrape": datetime.now().strftime("%d/%m/%Y"),
                                "statut": "À postuler", "nouveau": True
                            })
                            count += 1
                    except: continue
                print(f"{count} offres")
                time.sleep(2)
            except Exception as e:
                print("erreur")
        driver.quit()
    except Exception as e:
        print(f"\n  ⚠ HelloWork erreur critique")
    return offres

# ─── FUSION ───────────────────────────────────────────────────────────────────
def fusionner(existantes, nouvelles):
    ids  = {o["id"] for o in existantes if o.get("id")}
    cles = {(o["entreprise"].lower()[:20], o["titre"].lower()[:25]) for o in existantes}
    for o in existantes: o["nouveau"] = False
    ajouts = 0
    for o in nouvelles:
        uid = o.get("id", "")
        cle = (o["entreprise"].lower()[:20], o["titre"].lower()[:25])
        if uid in ids or cle in cles: continue
        if not o["entreprise"] or o["entreprise"] in ("N/A", ""): continue
        o["nouveau"] = True
        existantes.append(o)
        ids.add(uid)
        cles.add(cle)
        ajouts += 1
    return existantes, ajouts

# ─── GÉNÉRATION HTML ──────────────────────────────────────────────────────────
def generer_html(offres, ajouts):
    data_json  = json.dumps(offres, ensure_ascii=False)
    date_maj   = datetime.now().strftime("%d/%m/%Y à %H:%M")
    nb_cyber   = sum(1 for o in offres if o.get("type") == "cyber")
    nb_ia      = sum(1 for o in offres if o.get("type") == "ia")
    
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="UTF-8"><title>Mes Candidatures — Anass ASKEUR</title>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{{--bg:#080c14;--surface:#0d1420;--s2:#111d2e;--border:#1a2d45;--cyber:#00d4ff;--ia:#a855f7;--ok:#22c55e;--new:#ff6b35;--text:#e2eaf5;--muted:#5c7a99;}}
*{{margin:0;padding:0;box-sizing:border-box;}} body{{background:var(--bg);color:var(--text);font-family:'DM Mono',monospace;min-height:100vh;}}
body::before{{content:'';position:fixed;inset:0;background-image:linear-gradient(var(--border) 1px,transparent 1px),linear-gradient(90deg,var(--border) 1px,transparent 1px);background-size:40px 40px;opacity:0.12;pointer-events:none;}}
header{{padding:18px 32px;border-bottom:1px solid var(--border);background:rgba(8,12,20,0.97);backdrop-filter:blur(12px);position:sticky;top:0;z-index:100;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px;}}
.logo{{font-family:'Syne',sans-serif;font-weight:800;font-size:19px;}} .logo span{{color:var(--cyber);}} .logo em{{color:var(--ia);font-style:normal;}}
.hstats{{display:flex;gap:16px;align-items:center;flex-wrap:wrap;}} .stat{{text-align:center;font-size:10px;color:var(--muted);letter-spacing:1px;}} .stat strong{{display:block;font-size:20px;}}
.maj{{font-size:9px;color:var(--muted);letter-spacing:1px;text-align:right;line-height:1.6;}} .nbadge{{background:var(--new);color:#fff;font-size:10px;padding:3px 10px;border-radius:20px;font-weight:700;}}
.controls{{padding:12px 32px;display:flex;gap:8px;align-items:center;flex-wrap:wrap;border-bottom:1px solid var(--border);background:rgba(8,12,20,0.92);position:sticky;top:64px;z-index:99;}}
.search{{background:var(--surface);border:1px solid var(--border);color:var(--text);font-family:'DM Mono',monospace;font-size:12px;padding:7px 13px;border-radius:8px;outline:none;width:220px;}} .search:focus{{border-color:var(--cyber);}}
.fbtn{{padding:6px 13px;border-radius:8px;font-size:10px;letter-spacing:2px;cursor:pointer;font-family:'DM Mono',monospace;transition:all 0.2s;text-transform:uppercase;border:1px solid var(--border);background:transparent;color:var(--muted);}}
.fbtn:hover{{color:var(--text);border-color:var(--muted);}} .fa{{border-color:var(--text)!important;color:var(--text)!important;background:var(--s2)!important;}}
.fc{{border-color:var(--cyber)!important;color:var(--cyber)!important;background:rgba(0,212,255,0.08)!important;}} .fi{{border-color:var(--ia)!important;color:var(--ia)!important;background:rgba(168,85,247,0.08)!important;}}
.fn{{border-color:var(--new)!important;color:var(--new)!important;background:rgba(255,107,53,0.08)!important;}} .fs{{border-color:var(--ok)!important;color:var(--ok)!important;background:rgba(34,197,94,0.08)!important;}}
.ffav{{border-color:#eab308 !important;color:#eab308 !important;background:rgba(234,179,8,0.08)!important;}}
.frefuse{{border-color:#ef4444 !important;color:#ef4444 !important;background:rgba(239,68,68,0.08)!important;}}
.bgfav{{background:rgba(234,179,8,0.12);color:#eab308;border:1px solid #eab308;}} .bgfav:hover{{background:rgba(234,179,8,0.25);}}
.bentretien{{background:rgba(234,179,8,0.12);color:#eab308;border:1px solid #eab308;}} .bentretien:hover{{background:rgba(234,179,8,0.25);}}
.brefuse{{background:rgba(239,68,68,0.12);color:#ef4444;border:1px solid #ef4444;}} .brefuse:hover{{background:rgba(239,68,68,0.25);}}
.card.refuse {{opacity: 0.55; filter: grayscale(0.8); border-color: #ef444444;}}
.card.entretien {{border-color: #eab308; box-shadow: 0 0 15px rgba(234,179,8,0.15);}}
.count{{margin-left:auto;font-size:10px;color:var(--muted);letter-spacing:1px;}} .grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:12px;padding:18px 32px;}}
.card{{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:16px;transition:all 0.2s;position:relative;overflow:hidden;}}
.card::before{{content:'';position:absolute;top:0;left:0;right:0;height:3px;}} .card.cyber::before{{background:linear-gradient(90deg,var(--cyber),transparent);}} .card.ia::before{{background:linear-gradient(90deg,var(--ia),transparent);}}
.card.nouveau{{border-color:var(--new);box-shadow:0 0 10px rgba(255,107,53,0.15);}} .card:hover{{border-color:var(--muted);transform:translateY(-2px);box-shadow:0 6px 18px rgba(0,0,0,0.35);}}
.ct{{display:flex;align-items:flex-start;justify-content:space-between;margin-bottom:7px;}} .ce{{font-family:'Syne',sans-serif;font-weight:700;font-size:13px;flex:1;margin-right:7px;line-height:1.3;}}
.bgs{{display:flex;gap:4px;flex-wrap:wrap;}} .bg{{font-size:8px;padding:2px 6px;border-radius:3px;font-weight:700;letter-spacing:1px;white-space:nowrap;}}
.bgc{{background:rgba(0,212,255,0.12);color:var(--cyber);border:1px solid var(--cyber);}} .bgi{{background:rgba(168,85,247,0.12);color:var(--ia);border:1px solid var(--ia);}}
.bgn{{background:var(--new);color:#fff;}} .bgsrc{{background:var(--s2);color:var(--muted);border:1px solid var(--border);}}
.cp{{font-size:11px;color:var(--muted);margin-bottom:5px;line-height:1.4;}} .cm{{font-size:10px;color:var(--muted);margin-bottom:11px;}}
.cas{{display:flex;gap:6px;flex-wrap:wrap;align-items:center;}} .btn{{font-family:'DM Mono',monospace;font-size:10px;letter-spacing:1px;cursor:pointer;padding:6px 12px;border-radius:6px;border:none;transition:all 0.2s;text-transform:uppercase;text-decoration:none;display:inline-flex;align-items:center;gap:4px;}}
.bg2{{background:var(--s2);color:var(--text);border:1px solid var(--border);}} .bg2:hover{{border-color:var(--muted);}}
.bc{{background:var(--cyber);color:#000;font-weight:700;}} .bc:hover{{filter:brightness(1.12);}} .bi{{background:var(--ia);color:#fff;font-weight:700;}} .bi:hover{{filter:brightness(1.12);}}
.bsent{{background:rgba(34,197,94,0.12);color:var(--ok);border:1px solid var(--ok);cursor:default;}}
.bign{{background:transparent;color:#ff446688;border:1px solid #ff446622;font-size:9px;padding:3px 8px;}} .bign:hover{{border-color:#ff4466;color:#ff4466;}}
.empty{{text-align:center;padding:60px;color:var(--muted);font-size:12px;letter-spacing:2px;}}
</style></head><body>
<header>
  <div class="logo">Candid<span>Track</span><em>•AI</em></div>
  <div class="hstats">
    <div class="stat"><strong id="tt" style="color:var(--text)">{len(offres)}</strong>Total</div>
    <div class="stat"><strong id="tc" style="color:var(--cyber)">{nb_cyber}</strong>Cyber</div>
    <div class="stat"><strong id="ti" style="color:var(--ia)">{nb_ia}</strong>IA & Data</div>
    <div class="stat"><strong id="ts" style="color:var(--ok)">0</strong>Postulé</div>
    <div class="stat"><strong id="te" style="color:#eab308">0</strong>Entretiens</div>
    {"<span class='nbadge'>+" + str(ajouts) + " nouvelles</span>" if ajouts > 0 else ""}
  </div>
  <div class="maj">Mise à jour {date_maj}<br>FT · LBA · Adzuna · WTTJ · HelloWork · Remotive</div>
</header>
<div class="controls">
  <input class="search" id="search" placeholder="🔍 Entreprise, poste, ville..." oninput="render()">
  <button class="fbtn" onclick="setF('all',this)">Tout</button>
  <button class="fbtn" onclick="setF('cyber',this)">🔐 Cyber</button>
  <button class="fbtn" onclick="setF('ia',this)">🤖 IA & Data</button>
  <button class="fbtn fa" onclick="setF('todo',this)">⏳ À faire</button>
  <button class="fbtn" onclick="setF('sent',this)">✅ Postulées</button>
  <button class="fbtn" onclick="setF('entretien',this)">📞 Entretiens</button>
  <button class="fbtn" onclick="setF('refuse',this)">❌ Refusées</button>
  <button class="fbtn" onclick="setF('fav',this)">⭐ Favoris</button>
  <span class="count" id="clabel"></span>
</div>
<div class="grid" id="grid"></div>
<script>
const DATA={data_json}; 
const ST=JSON.parse(localStorage.getItem('st_anass_v8')||'{{}}'); 
const FAV=JSON.parse(localStorage.getItem('fav_anass_v8')||'{{}}'); 
let F='todo';

function save(){{localStorage.setItem('st_anass_v8',JSON.stringify(ST));}}
function saveFav(){{localStorage.setItem('fav_anass_v8',JSON.stringify(FAV));}}

function gs(o){{
    let val = ST[o.id] || o.statut || 'À postuler';
    if(val.startsWith('Postulé')) return 'Postulé';
    if(val.startsWith('Entretien')) return 'Entretien';
    return val;
}}

function getDp(o){{
    let val = ST[o.id] || '';
    return val.includes('|') ? val.split('|')[1] : '';
}}

function setF(f,btn){{
    F=f; 
    document.querySelectorAll('.fbtn').forEach(b=>b.className='fbtn'); 
    const m={{'all':'fa','cyber':'fc','ia':'fi','new':'fn','sent':'fs','todo':'fa','fav':'ffav','entretien':'ffav','refuse':'frefuse'}}; 
    btn.className='fbtn '+(m[f]||''); 
    render();
}}

function render(){{
  const q=document.getElementById('search').value.toLowerCase();
  const filtered=DATA.filter(o=>{{
    const s=gs(o); 
    if(s==='Ignoré' && F!=='fav') return false; 
    if(F==='cyber'&&o.type!=='cyber') return false; 
    if(F==='ia'&&o.type!=='ia') return false;
    if(F==='new'&&!o.nouveau) return false; 
    if(F==='sent'&&s!=='Postulé') return false; 
    if(F==='todo'&&s!=='À postuler') return false;
    if(F==='entretien'&&s!=='Entretien') return false;
    if(F==='refuse'&&s!=='Refusé') return false;
    if(F==='fav'&&!FAV[o.id]) return false;
    if(q&&!o.entreprise.toLowerCase().includes(q)&&!o.titre.toLowerCase().includes(q)&&!(o.lieu||'').toLowerCase().includes(q)) return false; 
    return true;
  }});
  
  document.getElementById('tt').textContent=DATA.length; 
  document.getElementById('tc').textContent=DATA.filter(o=>o.type==='cyber').length;
  document.getElementById('ti').textContent=DATA.filter(o=>o.type==='ia').length; 
  document.getElementById('ts').textContent=DATA.filter(o=>gs(o)==='Postulé').length;
  document.getElementById('te').textContent=DATA.filter(o=>gs(o)==='Entretien').length;
  document.getElementById('clabel').textContent=filtered.length+' offres';
  
  if(!filtered.length){{document.getElementById('grid').innerHTML='<div class="empty">// Aucune offre trouvée</div>';return;}}
  
  document.getElementById('grid').innerHTML=filtered.map(o=>{{
    const s=gs(o);
    const sent=s==='Postulé'; 
    const isEntretien=s==='Entretien';
    const isRefuse=s==='Refusé';
    const dp=getDp(o);
    const isFav = !!FAV[o.id];
    const bc=o.type==='cyber'?'bc':'bi'; 
    const src=o.source.replace('FranceTravail','FT').replace('WelcomeToTheJungle','WTTJ').replace('LaBonneAlternance','LBA');
    
    let extraClass = isRefuse ? 'refuse' : (isEntretien ? 'entretien' : '');
    
    let statusText = '';
    if(sent && dp) statusText = `<br><b style="color:var(--ok)">🚀 Postulé le ${{dp}}</b>`;
    else if(isEntretien && dp) statusText = `<br><b style="color:#eab308">📞 Entretien décroché le ${{dp}}</b>`;
    else if(isRefuse) statusText = `<br><b style="color:#ef4444">❌ Candidature refusée</b>`;

    let actionBtns = '';
    if(!sent && !isEntretien && !isRefuse) {{
        actionBtns = `<button class="btn bg2" onclick="mark('${{o.id}}')">✓ Postulé</button>`;
    }} else if (sent) {{
        actionBtns = `<button class="btn bentretien" onclick="markEntretien('${{o.id}}')">📞 Entretien !</button>
                      <button class="btn brefuse" onclick="markRefuse('${{o.id}}')">❌ Refusé</button>
                      <button class="btn bign" onclick="unmark('${{o.id}}')" title="Annuler">↩ Annuler</button>`;
    }} else if (isEntretien) {{
        actionBtns = `<button class="btn brefuse" onclick="markRefuse('${{o.id}}')">❌ Refusé suite à l'entretien</button>
                      <button class="btn bign" onclick="mark('${{o.id}}')" title="Annuler">↩ Annuler</button>`;
    }} else if (isRefuse) {{
        actionBtns = `<button class="btn bign" onclick="unmark('${{o.id}}')" title="Annuler l'état refusé">↩ Annuler</button>`;
    }}

    return `<div class="card ${{o.type}} ${{o.nouveau?'nouveau':''}} ${{extraClass}}">
        <div class="ct">
            <div class="ce">${{o.entreprise}}</div>
            <div class="bgs">
                ${{o.nouveau?"<span class='bg bgn'>🆕</span>":""}}
                <span class="bg ${{o.type==='cyber'?'bgc':'bgi'}}">${{o.type==='cyber'?'🔐':'🤖'}}</span>
                <span class="bg bgsrc">${{src}}</span>
            </div>
        </div>
        <div class="cp">${{o.titre}}</div>
        <div class="cm">
            📍 ${{o.lieu||'France'}} · 📅 Scrappé le ${{o.date_scrape}}
            ${{statusText}}
        </div>
        <div class="cas">
            <a class="btn ${{sent||isEntretien||isRefuse?'bsent':bc}}" href="${{o.lien}}" target="_blank">${{sent||isEntretien||isRefuse?'🔗 Voir l\\'offre':'🔗 Postuler'}}</a>
            ${{actionBtns}}
            <button class="btn ${{isFav?'bgfav':'bg2'}}" onclick="toggleFav('${{o.id}}')">${{isFav?'⭐ Retirer':'☆ Favori'}}</button>
            ${{!sent && !isEntretien && !isRefuse ? `<button class="btn bign" onclick="ign('${{o.id}}')">✕ Ignorer</button>` : ''}}
        </div>
    </div>`;
  }}).join('');
}}

function mark(id){{
    const d = new Date();
    const dateStr = d.toLocaleDateString('fr-FR') + ' à ' + d.toLocaleTimeString('fr-FR', {{hour: '2-digit', minute:'2-digit'}});
    ST[id] = 'Postulé|' + dateStr;
    save(); render();
}}
function markEntretien(id){{
    const d = new Date();
    const dateStr = d.toLocaleDateString('fr-FR');
    ST[id] = 'Entretien|' + dateStr;
    save(); render();
}}
function markRefuse(id){{
    ST[id] = 'Refusé';
    save(); render();
}}
function unmark(id){{
    delete ST[id];
    save(); render();
}}
function ign(id){{
    ST[id]='Ignoré';
    save(); render();
}}
function toggleFav(id){{
    if(FAV[id]) delete FAV[id]; else FAV[id] = true;
    saveFav(); render();
}}

render();
</script></body></html>"""

# ─── MAIN ─────────────────────────────────────────────────────────────────────
def main():
    print("="*65)
    print("  AutoCandid SCRAPER v8 — Anass ASKEUR")
    print("  Optimisé Anti-Bot : WTTJ & HelloWork")
    print("="*65)

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f: existantes = json.load(f)
        print(f"\n📂 {len(existantes)} offres existantes chargées")
    else:
        existantes = []
        print("\n📂 Première utilisation")

    nouvelles = []

    print(f"\n📡 France Travail...")
    ft = scraper_france_travail()
    nouvelles += ft
    print(f"   ✅ {len(ft)} offres FT")

    print(f"\n🎓 La Bonne Alternance...")
    lba = scraper_lba()
    nouvelles += lba
    print(f"   ✅ {len(lba)} offres LBA")

    print(f"\n🔍 Adzuna...")
    adz = scraper_adzuna()
    nouvelles += adz
    print(f"   ✅ {len(adz)} offres Adzuna")

    print(f"\n🌍 Remotive...")
    rem = scraper_remotive()
    nouvelles += rem
    print(f"   ✅ {len(rem)} offres Remotive")

    print(f"\n🌴 WTTJ (4 recherches larges) — Navigateur va s'ouvrir...")
    wttj = scraper_selenium_wttj()
    nouvelles += wttj
    print(f"   ✅ {len(wttj)} offres WTTJ")

    print(f"\n💼 HelloWork (4 recherches larges) — Navigateur va s'ouvrir...")
    hw = scraper_selenium_hellowork()
    nouvelles += hw
    print(f"   ✅ {len(hw)} offres HelloWork")

    print(f"\n🔄 Fusion...")
    toutes, ajouts = fusionner(existantes, nouvelles)
    print(f"   ✅ {ajouts} nouvelles — Total : {len(toutes)}")

    with open(DATA_FILE, "w", encoding="utf-8") as f: json.dump(toutes, f, ensure_ascii=False, indent=2)
    html = generer_html(toutes, ajouts)
    with open(HTML_FILE, "w", encoding="utf-8") as f: f.write(html)

    print(f"\n{'='*65}")
    print(f"  🎉 TERMINÉ !")
    print(f"  📊 {len(toutes)} offres ({ajouts} nouvelles)")
    print(f"\n  🌐 Double-clique sur 'mes_offres.html' !")
    print("="*65)

if __name__ == "__main__":
    main()