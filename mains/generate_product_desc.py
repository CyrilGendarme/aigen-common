################################################################
# Deprecated for now, but might live back again some day
################################################################s

import sys

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)
from content_creation.topic import *
from helpers.files_mgmt import *
from content_creation.linkedList_textParts import *
from content_publishing.shopify_mgmt import *
from docx import Document
import tkinter as tk

from content_creation.openAI.openAI_text import *
from helpers.strings_magnifier import *
from mains.generate_blog_post_steps.chose_website import *


doTasks("LPDB")

doc = Document()


products = readlLines_inTxtFile(productsListTxtFile)


def sanitizeOpenAIResult(text):
    text = remove_newline_beginCharacters(text)
    text = removeLastCharCR(text)
    text = removeBraces(text)
    # text = addSpaceBeforeSpecialEndingChar(text)
    # text = makeGoodCarriageReturn(text)
    return text


def getLinesFromOpenAIListResult(titles):

    titles = remove_newline_beginCharacters(titles)
    titles = removeLastCharCR(titles)
    titles = titles.split("\n")
    titles = [element for element in titles if len(element) > 10]
    titles[0] = sanitizeOpenAIResult(titles[0])
    titles[1] = sanitizeOpenAIResult(titles[1])
    return titles


for product in products:

    bulletList = []

    promptTitles = (
        "Trouve deux phrases, d'une longueur maximale de 100 caractères, pour vendre ce produit \""
        + product
        + '"'
    )
    titles = makeAnApiCall(promptTitles, True, False, 600)
    titles = getLinesFromOpenAIListResult(titles)

    promptBul_1 = (
        'Tu dois vendre ce produit : "'
        + product
        + "\".\nÉcris une phrase (d'une longueur maximale de 100 charactères) sur son histoire."
    )
    bul_1 = makeAnApiCall(promptBul_1, True, False, 600)
    bul_1 = sanitizeOpenAIResult(bul_1)
    bulletList.append(bul_1)

    promptBul_2 = (
        'Tu dois vendre ce produit : "'
        + product
        + "\".\nTrouve deux arguments de vente lié à la spiritualité (d'une longueur maximale de 80 charactères)."
    )
    arguments = makeAnApiCall(promptBul_2, True, False, 500)
    arguments = getLinesFromOpenAIListResult(arguments)
    bulletList.append(arguments[0])
    bulletList.append(arguments[1])

    bulletList.append("$$$$ CARACTERISTIQUES $$$")
    bulletList.append("Livraison standard offerte")

    promptTxt = (
        'Écris une fiche de vente contenant entre 150 et 200 mots pour ce produit : "'
        + product
        + '".\n\nCritères à respecter pour la rédaction :\nLe texte faire 150 à 200 mots de long.\nLe texte doit utiliser un vocabulaire spirituel et mystique.\nLe texte doit être composés de paragraphes faisant une à deux phrases, séparés par un retour à la ligne.'
    )
    text = makeAnApiCall(promptTxt, True, False, 2500)
    # text = makeAnApiCall_forContentOptimization(text, 1200)

    promptTextOptimization = (
        'Tu es un le meilleur marketeur et rédacteur SEO au monde. Voici une fiche de vente. \n" '
        + text
        + "\"\n\nCorrige et améliore-le.\nDivise le également en paragraphe d'une longueur de 30 à 70 mots."
    )
    text = makeAnApiCall(promptTextOptimization, False, True, 3000)
    text = sanitizeOpenAIResult(text)

    doc.add_heading(titles[0], 2)
    for item in bulletList:
        doc.add_paragraph(item, style="ListBullet")
    doc.add_paragraph("")
    doc.add_heading(titles[1], 2)
    doc.add_paragraph(text)
    doc.add_page_break()

doc.save(productsDoc)


