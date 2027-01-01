"""Tests de l'API, sans Ollama ni Chroma : le moteur est remplacé par un faux."""
import json

import pytest

from app import LONGUEUR_MAX, creer_app, empreinte

MORCEAUX = {
    "owasp-p1-c1": {"id": "owasp-p1-c1", "doc_id": "owasp", "page_debut": 1, "page_fin": 1, "section": "S1"},
    "nist-p2-c1": {"id": "nist-p2-c1", "doc_id": "nist", "page_debut": 2, "page_fin": 3, "section": "S2"},
}
CLE = b"cle-de-test"


def faux_repondre(question: str) -> dict:
    if "capitale" in question:
        return {"reponse": "Les documents fournis ne permettent pas de répondre à cette question.",
                "refus": False, "refus_impose": True, "citations": [],
                "passages_fournis": ["owasp-p1-c1", "nist-p2-c1"], "reponse_modele": "Paris"}
    if "panne" in question:
        raise RuntimeError("Ollama injoignable")
    return {"reponse": "Une réponse sourcée.", "refus": False, "refus_impose": False, "citations": [2],
            "passages_fournis": ["owasp-p1-c1", "nist-p2-c1"], "reponse_modele": "brute"}


@pytest.fixture
def client(tmp_path):
    app = creer_app(faux_repondre, MORCEAUX, cle_journal=CLE, chemin_journal=tmp_path / "api.log")
    app.config["TESTING"] = True
    return app.test_client(), tmp_path / "api.log"


def test_health(client):
    c, _ = client
    r = c.get("/health")
    assert r.status_code == 200 and r.get_json() == {"statut": "ok"}


def test_question_valide_renvoie_reponse_et_sources(client):
    c, _ = client
    r = c.post("/question", json={"question": "Qu'est-ce que le slopsquatting ?"})
    assert r.status_code == 200
    d = r.get_json()
    assert d["reponse"] == "Une réponse sourcée." and d["refus"] is False
    assert d["sources"] == [{"numero": 2, "document": "nist", "page_debut": 2, "page_fin": 3, "section": "S2"}]


def test_refus_impose_sans_sources_ni_reponse_brute(client):
    c, _ = client
    d = c.post("/question", json={"question": "Quelle est la capitale de la France ?"}).get_json()
    assert d["refus"] is True and d["sources"] == []
    assert "Paris" not in json.dumps(d, ensure_ascii=False)


@pytest.mark.parametrize("corps", [
    {},                                   # champ manquant
    {"question": 42},                     # mauvais type
    {"question": "   "},                  # vide après nettoyage
    {"question": "ab"},                   # trop courte
    {"question": "x" * (LONGUEUR_MAX + 1)},
    {"question": "ok ok", "extra": 1},    # champ inattendu
    {"question": "bonjour\u200bcaché"},   # caractère invisible
    ["question"],                          # pas un objet
])
def test_entrees_invalides(client, corps):
    c, _ = client
    assert c.post("/question", json=corps).status_code == 400


def test_pas_du_json(client):
    c, _ = client
    assert c.post("/question", data="question=bonjour").status_code == 415


def test_requete_trop_volumineuse(client):
    c, _ = client
    r = c.post("/question", data=json.dumps({"question": "x" * 10_000}), content_type="application/json")
    assert r.status_code == 413


def test_erreur_interne_sans_details(client):
    c, _ = client
    r = c.post("/question", json={"question": "simule une panne"})
    assert r.status_code == 500 and "Ollama" not in r.get_data(as_text=True)


def test_methode_et_route(client):
    c, _ = client
    assert c.get("/question").status_code == 405
    assert c.get("/inconnue").status_code == 404


def test_journal_sans_texte_de_question(client):
    c, chemin = client
    question = "Question confidentielle sur le slopsquatting"
    c.post("/question", json={"question": question})
    contenu = chemin.read_text(encoding="utf-8")
    assert question not in contenu and "slopsquatting" not in contenu
    ligne = json.loads(contenu.strip().splitlines()[-1])
    assert ligne["empreinte"] == empreinte(question, CLE) and ligne["longueur"] == len(question)


def test_empreinte_depend_de_la_cle():
    assert empreinte("q", b"a") != empreinte("q", b"b")
    assert empreinte("q", b"a") == empreinte("q", b"a")
