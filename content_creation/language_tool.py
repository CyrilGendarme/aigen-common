####################################################################
############################ DEPRECATED ############################
####################################################################


import time
import sys

sys.path.insert(1, "C:\Programmation\projets\BlogArticleAiGen")
from helpers.files_mgmt import *
from threading import Thread
from docx import Document


remainingTextCorrection = 0


def languageTool_checkMistakes(text, lang):

    api_url = "https://api.languagetoolplus.com/v2/check"
    previousMistakesNb = 0
    pseudoConvergenceMakerCnt = 100

    if lang == "fr":
        lang = "fr-FR"
    elif lang == "nl":
        lang = "nl-NL"
    elif lang == "en":
        lang = "en-US"
    elif lang == "de":
        lang = "de-DE"

    remainingMistakes = 999

    while remainingMistakes != 0:

        print("one correction done   --> " + str(pseudoConvergenceMakerCnt))

        offsetCorrection = 0

        data = {
            "text": text,
            "language": lang,
            "username": "info.la.porte.du.bonheur@gmail.com",
            "apiKey": "pit-K17y6r8FXpay",
        }

        time.sleep(0.1)
        response = requests.post(api_url, data=data)

        if response.status_code == 200:
            results = response.json()
            corrected_text = text
            remainingMistakes = len(results["matches"])

            if remainingMistakes == previousMistakesNb:
                pseudoConvergenceMakerCnt -= 1
                if pseudoConvergenceMakerCnt <= 0:
                    return corrected_text

            if remainingMistakes == 0:  # si pas d'erreur
                return corrected_text

            for mistake in results["matches"]:

                try:
                    temp = mistake["replacements"][0].get("value")
                    offsetCorrection_temp = len(temp) - mistake["length"]
                    offsetCorrection += offsetCorrection_temp
                    corrected_text = (
                        corrected_text[
                            : mistake["offset"]
                            + offsetCorrection
                            - offsetCorrection_temp
                        ]
                        + temp
                        + corrected_text[
                            mistake["offset"]
                            + mistake["length"]
                            + offsetCorrection
                            - offsetCorrection_temp :
                        ]
                    )
                except:
                    remainingMistakes -= 1
                    return corrected_text
            text = corrected_text

        else:
            return (
                "Erreur lors de l'appel à l'API    |   "
                + str(response.status_code)
                + "    |   "
                + response.text
            )

        previousMistakesNb = remainingMistakes

    return corrected_text


def languageTool_checkMistakes_node(node, simpleTxtIsPassed=True):
    if simpleTxtIsPassed:
        text = node
    else:
        text = node.string

    corrected_text = languageTool_checkMistakes(text)

    if not simpleTxtIsPassed:
        node.string = corrected_text
        node.correctionDone = True
    print("ERROR ON LANGUAGE TOOL   -->  CASE D (should never happen)")
    return corrected_text
