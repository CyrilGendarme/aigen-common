import os
import random
import re
import sys

from bs4 import BeautifulSoup
from docx import Document

from mains import mains_vars

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)

from helpers.langs_dictionnaries import *

open_ai_adverbs_and_adjectives = [
    "timeless",
    "countless",
    "profound",
    "vivid",
    "globally",
    "vividly",
    "transformative",
    "vibrant",
]

open_ai_expressions_dict = {
    "in today's fast-paced world": [
        "in our society",
        "in the modern age",
        "today",
        "nowadays",
        "",
        "",
    ],
    "In today's fast-paced world": [
        "In our society",
        "In the modern age",
        "Today",
        "Nowadays",
        "These days",
    ],
    "embark on": [
        "start",
        "embark on",
        "initiate",
        "undertake",
    ],
    "Embark on": [
        "Start",
        "Embark on",
        "Initiate",
    ],
    "journey": [
        "new quest",
        "path",
        "journey",
        "experience",
    ],
    "highlights": [
        "underlines",
        "showcases",
        "brings attention to",
        "spotlights",
        "features",
    ],
    "highlight": [
        "underline",
        "showcase",
        "bring attention to",
        "spotlight",
        "feature",
    ],
    "insights": ["revelations", "grasps", "perspectives", "knowledge", "wisdom"],
    "insight": ["understanding", "grasp", "wisdom", "comprehension"],
    "delves into": ["explores", "investigates", "examines", "analyzes"],
    "Delves into": ["explores", "Investigates", "Examines", "Analyzes"],
    "delve into": ["explore", "investigate", "examine", "analyze"],
    "Delve into": ["Explore", "Investigate", "Examine", "Analyze"],
    "dives into": ["explores", "investigates", "examines", "analyzes"],
    "Dives into": ["explores", "Investigates", "Examines", "Analyzes"],
    "dive into": ["explore", "investigate", "examine", "analyze"],
    "Dives into": ["Explore", "Investigate", "Examine", "Analyze"],
    "imagery": ["illustration", "depiction", "representation"],
    "profound": ["deep", "meaningful", "significant"],
    "cutting-edge": ["innovative", "modern"],
    "glimpse into": ["look into", "view into"],
    "landscape": ["scene", "stage", "landscape"],
    "stunning": ["amazing", "stunning", "impressive"],
    "captivating": ["fascinating", "charming", "captivating"],
    "showcases": ["exposes", "displays", "promotes", "brings to light"],
    "blends": ["combines", "mixes", "merges"],
    "eager to": ["excited to", "eager to", "ready to"],
    "blend of": ["combination of", "mix of", "mix of"],
}


# def capitalize_sentences(text):
#      # Split the text based on sentence-ending punctuation and newline characters
#     sentences = re.split(r'(?<=[.!?])\s+|\n+', text)

#     # Capitalize the first letter of each sentence or line
#     capitalized_sentences = [sentence.capitalize() for sentence in sentences]

#     # Join the sentences back together, adding spaces after punctuation and newlines
#     result = re.sub(r'(?<=[.!?])\s+', ' ', ' '.join(capitalized_sentences))
#     result = re.sub(r'(?<=\n)', ' ', result)  # Ensure that newlines are preserved correctly

#     return result


# Used during main content generation
def remove_openai_specific_expressions(text):
    # Join the words into a regex pattern, making sure to match whole words
    pattern = (
        r"\b(?:" + "|".join(map(re.escape, open_ai_adverbs_and_adjectives)) + r")\b"
    )
    text = re.sub(pattern, " ", text)

    def replacement(match):
        word = match.group(0)
        # Get the list of replacements for the matched word
        replacements = open_ai_expressions_dict.get(word, [])
        # Choose a random replacement if the list is not empty
        return random.choice(replacements) if replacements else word

    # Create a pattern that matches any of the keys in the replacement_dict
    pattern = (
        r"\b(?:"
        + "|".join(re.escape(key) for key in open_ai_expressions_dict.keys())
        + r")\b"
    )

    # Use re.sub with the replacement function to replace occurrences in the text
    # Then remove double spaces (result of words removal)
    return re.sub(pattern, replacement, text).replace("  ", "")
    # return capitalize_sentences(re.sub(pattern, replacement, text)):


# Used for images generation
def replaceAllShittyCharacters(imageName):
    imageName = imageName.replace("?", "")
    imageName = imageName.replace(",", "")
    imageName = imageName.replace(".", "")
    imageName = imageName.replace("_", " ")
    imageName = imageName.replace(" : ", " ")
    imageName = imageName.replace("'", " ")
    imageName = imageName.replace('"', "")
    imageName = imageName.replace("&", " ")
    imageName = imageName.replace("&", "")
    imageName = imageName.replace("(", "")
    imageName = imageName.replace(")", "")
    imageName = imageName.replace(",", "")
    imageName = imageName.replace("#", "")
    imageName = imageName.replace("'", "")
    imageName = imageName.replace("/'", "")
    imageName = imageName.replace(":", "")
    imageName = imageName.replace("    ", " ")
    imageName = imageName.replace("   ", " ")
    imageName = imageName.replace("  ", " ")

    testTemp = True
    while testTemp == True:
        testTemp = False
        if (
            imageName.endswith("\n")
            or imageName.endswith(" ")
            or imageName.endswith("?")
            or imageName.endswith("!")
            or imageName.endswith('"')
            or imageName.endswith("'")
        ):
            testTemp = True
            imageName = imageName[:-1]
    return imageName


def removeBraces(string):
    try:
        while string[0] == '"' or string[0] == "'":
            string = string[1:]
        while string.endswith('"') or string.endswith("'") or string.endswith(" "):
            string = string[:-1]
    except:
        pass
    return string


def removeLastCharCR(text):
    if text.startswith("\n"):
        text = text[1:]
    if text.endswith("\n\n\n"):
        text = text[:-3]
    elif text.endswith("\n\n"):
        text = text[:-2]
    elif text.endswith("\n"):
        text = text[:-1]
    return text


def remove_newline_beginCharacters(string):
    try:
        while (
            string[0] == ")"
            or string[0] == "\n"
            or string[0].isdigit()
            or string[0] == " "
            or string[0] == '"'
            or string[0] == "'"
            or string[0] == "_"
        ):
            string = string[1:]
    except:
        pass
    return string


# Was used for the first version of the software, where a finer-tuning of the expectations was needed for some text chapters generation
def removeXbeforeChapterTitle(txt):
    if txt.startswith("x "):
        txt = txt[2:]
    return txt


# Used for excerpt generation during post publishing
def getMax120FirstSentences(text):

    isFirstSentence = True

    text = text.replace("<p>", "")
    text = text.replace("</p>", "")

    sentences = re.split(r"(?<=[.!?])", text)

    extracted_sentences = ""
    character_count = 0

    for sentence in sentences:

        character_count += len(sentence)

        if character_count >= 120:
            break

        if not sentence.startswith(" ") and not isFirstSentence:
            sentence = " " + sentence
            isFirstSentence = False

        extracted_sentences = extracted_sentences + sentence

    return extracted_sentences


def makeSureThatLastCharIsPunc(text):
    savedText = text
    try:
        punc = [".", "!", "?", "。"]
        lastCharWasPunk = False

        while not lastCharWasPunk:
            if text[-1] and text[-1] not in punc:
                text = text[:-1]
            else:
                lastCharWasPunk = True

        return text
    except Exception:
        return savedText


def createParagraphs(text):
    listOfTokens_fr = [
        "Dans cet article",
        "Aujourd'hui",
        "De plus",
        "Enfin",
        "Par ailleurs",
        "Si vous",
        "En effet",
        "Ainsi",
        "En tant que",
    ]
    listOfTokens_en = [
        "Dans cet article",
        "Aujourd'hui",
        "De plus",
        "Enfin",
        "Par ailleurs",
        "Si vous",
        "En effet",
        "Ainsi",
        "En tant que",
    ]

    listOfTokens = listOfTokens_en + listOfTokens_fr

    for token in listOfTokens:
        text = text.replace(token, "\n" + token)

    listOfTokens2 = ["?"]
    for token in listOfTokens2:
        text = text.replace(token, token + "\n")

    listOfTokens = [
        "1.",
        "2.",
        "3.",
        "4.",
        "5.",
        "6.",
        "7.",
        "8.",
        "9.",
        "10.",
        "1 .",
        "2 .",
        "3 .",
        "4 .",
        "5 .",
        "6 .",
        "7 .",
        "8 .",
    ]
    for token in listOfTokens:
        text = text.replace(token, "-")

    text = remove_newline_beginCharacters(text)

    return text


# specific to wordpress
def extract_path_from_url(url):
    start_index = url.find("/wp-content/uploads/")
    if start_index != -1:
        path = url[start_index:]
        return path
    else:
        return None


def getMainSlugFromURL(url):
    url = url.split("/")
    url = url[-1]
    url = url.split(".jpg")
    url = url[0]
    url = url.split(".png")
    url = url[0]
    return url


# Used for chapter titles
def removeLastCharIfPeriod(text):
    if text.endswith("."):
        text = text[:-1]
    return text


def noCarriageReturnAtEnd(text):
    while text.endswith("\n"):
        text = text[:-1]
    return text


def sublimeParagraph(text):
    try:
        while text.endswidth(" "):
            text = text[:-1]
        text.replace(" .", ".")
        text.replace(" , ", ", ")
        text = text.replace(" ,", ",")
        text = makeSureThatLastCharIsPunc(text)
        return text
    except Exception:
        return text


# Used to save some so-so results from openAI text generation
def makeAllTitleH2(text):
    text = text.replace("< ", "<")
    text = text.replace(" >", ">")
    text = text.replace("\H1", "\h2")
    text = text.replace("\H3", "\h2")
    text = text.replace("\H4", "\h2")
    text = text.replace("\H5", "\h2")
    text = text.replace("H1", "h2")
    text = text.replace("H3", "h2")
    text = text.replace("H4", "h2")
    text = text.replace("H5", "h2")

    text = text.replace("\h1", "\h2")
    text = text.replace("\h3", "\h2")
    text = text.replace("\h4", "\h2")
    text = text.replace("\h5", "\h2")
    text = text.replace("h1", "h2")
    text = text.replace("h3", "h2")
    text = text.replace("h4", "h2")
    text = text.replace("h5", "h2")

    text = text.replace("&nbsp", " ")

    text = removeHtmlFormatting(text, True)
    return text


def removeHtmlFormatting(text, inline_only=False):
    if inline_only:
        text = text.replace("<em>", "")
        text = text.replace("</em>", "")
        text = text.replace("<br>", "")
        text = text.replace("</br>", "")
        text = text.replace("<br/>", "")
        text = text.replace("<strong>", "")
        text = text.replace("</strong>", "")
        text = text.replace("<Strong>", "")
        text = text.replace("</Strong>", "")
        text = text.replace("<b>", "")
        text = text.replace("</b>", "")
        text = text.replace("<b/>", "")
        return text
    else:
        try:
            soup = BeautifulSoup(text, features="html.parser")
            text = soup.get_text()
        except:
            pass

        text = removeHtmlFormatting(text, True)
        return text


def removeBlankBefore(text):
    try:
        while text.startswidth(" "):
            text = text[1:]
        return text
    except Exception:
        return text


def removeFirstCharBlanc_and_ListFormatting(text):

    newText = ""

    lines = text.split("\n")

    for line in lines:

        if len(line.strip()) < 2:
            continue

        line = removeBlankBefore(line)

        if len(line) >= 2 and line[0].isalpha() and line[1] == ":" and line[2] == " ":
            line = line[3:]
        elif (
            len(line) >= 2
            and line[0].isalpha()
            and line[1] == " "
            and line[2] == ":"
            and line[3] == " "
        ):
            line = line[4:]
        elif len(line) >= 2 and line[0].isalpha() and line[1] == ":":
            line = line[2:]
        elif len(line) >= 2 and line[0].isalpha() and line[1] == " " and line[2] == ":":
            line = line[3:]

        newText += line + "\n"

    newText = newText[:-1]

    return newText


def create_meta_desc_from_desc(desc):
    sentences_init = desc.split(".")
    sentences_init.pop()  # Remove the empty string at the end of the split result
    sentences = [sentence.lstrip() + "." for sentence in sentences_init]

    min_length = 110
    max_length = 160
    combined_sentences = ""
    last_sentence = ""

    for sentence in sentences:
        proposed_length = len(combined_sentences + sentence) + 1
        if proposed_length > max_length:
            last_sentence = sentence
            break
        combined_sentences += sentence + " "

    if last_sentence == "" and combined_sentences != "":
        combined_sentences = combined_sentences[:-1]

    if len(combined_sentences) < min_length:
        if combined_sentences == "":
            combined_sentences += last_sentence[: max_length - 5] + "..."
        else:
            combined_sentences += (
                last_sentence[: max_length - len(combined_sentences) - 5] + "..."
            )

    return combined_sentences


def is_only_whitespace(input_string):
    return len(input_string.strip()) == 0


def replaceBeaconsInString(stringWithBeacons, tokens, cnt=0):
    if type(tokens) != list:
        tokens = [tokens]

    if cnt != 0:
        strCnt = str(cnt)
        tokens.insert(0, strCnt)

    for valeur in tokens:
        stringWithBeacons = stringWithBeacons.replace("$$$", valeur, 1)

    return stringWithBeacons


def manage_l_d_latin_languages(word, is_first_word=False):
    if word.startswith("D'"):
        if not is_first_word:
            word = word.replace("D'", "d'")
        word = word[:2] + word[2].upper() + word[3:]
    elif word.startswith("L'"):
        if not is_first_word:
            word = word.replace("L'", "l'")
        word = word[:2] + word[2].upper() + word[3:]
    return word


def capitalize_after_special_characters(word):
    result = []
    capitalize_next = False

    for char in word:
        if capitalize_next:
            result.append(char.upper())
            capitalize_next = False
        else:
            result.append(char)

        if char in ["-", "¿"]:
            capitalize_next = True

    return "".join(result)


def custom_capitalize_text(text, slug, is_qa=False, is_conclusion=False):
    if slug == "ca":
        slug = "ct"

    if slug == "uk":
        slug = "ua"

    # Q-A and Conclusion sections -> use hardcoded translations
    # Btw, "mains_vars.bookDoc == None" looks shit but is required for now, until project split
    if is_qa and mains_vars.bookDoc == None:
        return QA_dict[slug]
    elif is_conclusion and mains_vars.bookDoc == None:
        return Conclusion_dict[slug]
    # Otherwise, apply custom capitalization
    else:

        words_not_to_capitalize = dict_wordsNotToCapitalize[slug]

        # Case of the lang not ot be modified (asians, German)
        if len(words_not_to_capitalize) == 0:
            return text

        words = text.split()
        modified_words = []
        cnt = 0
        for word in words:
            if cnt == 0:
                word = word.capitalize()
                word = manage_l_d_latin_languages(word, True)
                word = capitalize_after_special_characters(word)

            elif word.lower() not in words_not_to_capitalize:
                word = word.capitalize()
                word = manage_l_d_latin_languages(word)
                word = capitalize_after_special_characters(word)

            else:
                word = word.lower()

            # Special cases management
            if "est-Ce" in word:
                word = word.replace("est-Ce", "est-ce")

            modified_words.append(word)
            cnt += 1

        return " ".join(modified_words)


def custom_capitalize_docx(docx_path):
    doc = Document(docx_path)

    lang = docx_path.split("/")[-1].split(".")[0]

    #  If base .docx, lang is "en"
    if (" ") in lang:
        lang = "English"

    inv_lang_dict = {v: k for k, v in dict_langs_longer.items()}

    slug = changeSomeExtension_inverted(inv_lang_dict.get(lang))

    h2_count = 0
    for paragraph in doc.paragraphs:
        if paragraph.style.name == "Heading 2":
            h2_count += 1

    cnt = 0
    for paragraph in doc.paragraphs:
        if paragraph.style.name in ["Heading 1", "Heading 2"]:
            if cnt == h2_count - 1:
                paragraph.text = custom_capitalize_text(
                    paragraph.text, slug, True, False
                )
            elif cnt == h2_count:
                paragraph.text = custom_capitalize_text(
                    paragraph.text, slug, False, True
                )
            else:
                paragraph.text = custom_capitalize_text(paragraph.text, slug)
            cnt += 1

    doc.save(docx_path)


# Used to correct already created titles of translated articles
if __name__ == "__main__":
    dir_path = "/home/rdpuser/Documents/AiGen"

    for root, dirs, files in os.walk(dir_path):
        for file in files:
            if file.endswith(".docx"):

                file_path = os.path.join(root, file)
                print(f"done for : {file_path}")
                custom_capitalize_docx(file_path)
