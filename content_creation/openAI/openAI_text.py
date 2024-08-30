import sys, os

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)

import random

import openai

import mains.mains_vars as mains_vars

import content_creation.openAI.openAI_config as openAI_config
from helpers.debugging import *
from helpers.langs_dictionnaries import *
from helpers.miscs import *
from helpers.strings_magnifier import *
from sites_config.actual_config import *

nbOfRateLimitError = 1


#####################################################################
# API calls (and mgmt of the results) made to the text generation
# endpoints. Commonalization hasn't been made on purpose, because
# the avalaible models evolution made it a constant work in progress
#####################################################################


def generate_title(aTopic, topic):
    prompt = replaceBeaconsInString(openAI_config.titlePrompt, topic)
    condition = ""
    while condition != "a":
        title = makeAnApiCall(prompt, False)
        title = remove_newline_beginCharacters(title)
        if title.endswith('"') or title.endswith("'"):
            title = title[:-1]

        if debugging:
            condition = "a"
        else:
            condition = input("Press 'a' if ok : ")

    title = aTopic.add_title(title)
    return title


# Was used in a previous version, where the chapters were generated through API calls
def generate_chapters(aTopic, title, topic):
    condition = ""
    while condition != "a":
        nb = random.randint(openAI_config.minChapterNum, openAI_config.maxChapterNum)
        prompt = replaceBeaconsInString(openAI_config.chapterPrompt, title, nb)
        chapters = makeAnApiCall(prompt, True)
        if debugging:
            condition = "a"
        else:
            condition = input("Press 'a' if ok : ")
    return chapters


# Used for specific calls, whose prompts are dynamically built somewhere else in the code
def makeAnApiCall(
    promptTxt,
    hasToBeMuchVaried,
    isForLinkTitle=False,
    tokens=openAI_config.tokenLimit,
    useModel_2=False,
):

    mains_vars.hasCreatedContent = True

    timeToSleep = 5

    presence_penalty_toUse = openAI_config.presence_penalty
    if hasToBeMuchVaried:
        presence_penalty_toUse += 1

    presence_penalty_toUse = presence_penalty_toUse + random.uniform(-0.05, 0.05)
    frequency_penalty_toUse = openAI_config.frequency_penalty + random.uniform(
        -0.05, 0.05
    )
    temp_toUse = openAI_config.modelTemp + random.uniform(-0.05, 0.05)

    hasBeenDone = False
    while not hasBeenDone:
        try:
            if useModel_2:
                actualmodel = openAI_config.model_engine_text_2
            else:
                actualmodel = openAI_config.model_engine_text

            completion = openai.ChatCompletion.create(
                model=actualmodel,
                messages=[
                    {"role": "system", "content": openAI_config.txtAuthorStyle},
                    {"role": "user", "content": promptTxt},
                ],
                n=1,
                stop=None,
                presence_penalty=presence_penalty_toUse,
                frequency_penalty=frequency_penalty_toUse,
                temperature=temp_toUse,
            )

            hasBeenDone = True
            return completion.choices[0].message["content"]

        except openai.error.RateLimitError:
            custom_log(
                "makeAnApiCall -  RateLimitError nb "
                + str(nbOfRateLimitError)
                + " -->  sleep "
                + str(timeToSleep)
                + " sec",
                3,
                timeToSleep,
            )
            timeToSleep = timeToSleep + 2
        except openai.error.APIError:
            custom_log(
                "makeAnApiCall -  APIError  on : "
                + promptTxt
                + "\n -->  sleep "
                + str(timeToSleep)
                + " sec",
                3,
                timeToSleep,
            )
            timeToSleep = timeToSleep + 2
        except openai.OpenAIError as error:
            custom_log(
                f"makeAnApiCall - OpenAI API Error: {error}"
                + " on : "
                + promptTxt
                + "\n  sleep "
                + str(timeToSleep)
                + " sec",
                3,
                timeToSleep,
            )
            timeToSleep = timeToSleep + 2
        except openai.error.ServiceUnavailableError as e:
            custom_log("makeAnApiCall - Timeout Error", 3, 2)
        except openai.error.Timeout as e:
            custom_log("makeAnApiCall - Timeout Error", 3, 5)
        except Exception as e:
            custom_log("makeAnApiCall - OTHER ERROR (not handled)" + str(e), 4, 0)
            sys.exit(1)


def makeAnApiCall_findBestTags(txt, tags):

    mains_vars.hasCreatedContent = True

    promptTxt = f"Associe des mots-clés pertinents (très haut niveau de collération) à ce texte en utilisant la liste suivante :  \n{', ' .join(tags)}\n\nSélectionne au maximum 2 mots-clés réellement pertinents (c'est ok si tu en proposes 0, 1 ou 2) de la liste pour les associer au texte suivant : \n\"{txt}\""

    hasBeenDone = False
    while not hasBeenDone:
        try:
            completion = openai.Completion.create(
                model=openAI_config.instruct_model,
                prompt=promptTxt,
                max_tokens=int(openAI_config.tokenLimit * 0.2),
                n=1,
                stop=None,
                echo=False,
                presence_penalty=openAI_config.presence_penalty,
                frequency_penalty=openAI_config.frequency_penalty,
                temperature=openAI_config.modelTemp,
            )
            hasBeenDone = True
            choices = completion.choices
            suggestions = [choice.text.strip() for choice in choices]
            return suggestions

        except openai.error.RateLimitError:
            custom_log(
                "findBestTag -  RateLimitError nb "
                + str(nbOfRateLimitError)
                + " -->  sleep 20 sec",
                3,
                20,
            )
        except openai.error.APIError:
            custom_log("findBestTag -  APIError -->  sleep 20 sec", 3, 20)
        except openai.error.InvalidRequestError as e:
            custom_log("findBestTag -  InvalidRequestError : \n " + e, 3, 0)
            promptTxt = promptTxt[:-20]
        except AttributeError as e:
            custom_log("findBestTag -  AttributeError  :  " + str(e), 3, 0)
        except openai.error.Timeout as e:
            custom_log("findBestTag -  Timeout Error -->  sleep 5 sec", 3, 5)
        except openai.error.ServiceUnavailableError as e:
            custom_log("findBestTag -  ServiceUnavailableError -->  sleep 2 sec", 3, 2)
        except Exception as e:
            custom_log("findBestTag - OTHER ERROR (not handled)" + str(e), 4, 0)
            sys.exit(1)


def makeAnApiCall_forContentOptimization(txt, isQA=False):

    mains_vars.hasCreatedContent = True

    if isQA:
        if mains_vars.promptLang == "en":
            promptSys = "You're the best SEO copywriter in the world. Regards to the following tasks, here is a list of conditions :\nDon't talk about you or your task\nDon't add any element of the prompt in your answer. \nDon't mention SEO, marketing, web content creation or ranking in your answer.\nDon't include a conclusion in your response.\nTheir shouldn't been any grammar or spelling mistakes. Repeat the process untill grammar and spelling are perfects."
            promptUser = "Correct and extend that FAQ (Q/A) : \n" + txt
        elif mains_vars.promptLang == "fr":
            promptSys = "Tu es le meilleur rédacteur SEO et correcteur de grammaire au monde. Concernant les tâches suivantes, voici une liste de conditions :\nNe parlez pas de toi ou de ta tâche.\nN'ajoute aucun élément de l'énoncé dans ta réponse.\nN'évoque pas la rédaction SEO, le marketing, la création de contenu web ou le référencement.\nN'inclus pas de conclusion dans le texte. \nIl ne doit y avoir aucune faute de grammaire ou d'orthographe. Répète le processus jusqu'à ce que la grammaire et l'orthographe soient parfaites."
            promptUser = "Corrige et étends cette FAQ (Q/R) : \n" + txt
        else:
            sys.exit(1)
    else:
        if trueOneOnFourTimes():
            if mains_vars.promptLang == "en":
                promptSys = (
                    "You're the best SEO copywriter in the world. Regards to the following tasks, here is a list of conditions :\nDon't talk about you or your task\nDon't add any element of the prompt in your answer. \nDon't include untranslated content in the asnwer.\nImprove the text to optimize its SEO ranking.\nAvoid long sentences, try to keep them short.\nDon't mention SEO, marketing, web content creation or ranking in your answer.\nDon't include a conclusion in your response.\nTry to add factual, relevant and interesting facts in the text.\nYou can mention the blog you are working for ("
                    + openAI_config.blogName
                    + ").\nThe text must be at least 160 words long.\nYou can rewrite/iterate until these conditions are met.\nDivide the text into paragraphs of 20 to 45 words long.\nOnly proper nouns should be capitalized.\nTheir shouldn't been any grammar or spelling mistakes. Repeat the process untill grammar and spelling are perfects."
                )
                promptUser = "Optimize that text : \n" + txt
            elif mains_vars.promptLang == "fr":
                promptSys = (
                    "Tu es le meilleur rédacteur SEO au monde. Concernant les tâches suivantes, voici une liste de conditions :\nNe parlez pas de toi ou de ta tâche.\nN'ajoute aucun élément de l'énoncé dans ta réponse.\nNe répète pas le contenu original non traduit dans la réponse.\nAméliore le texte pour optimiser son classement SEO.\nÉvite les phrases longues, essaie de les garder courtes.\nN'évoque pas la rédaction SEO, le marketing, la création de contenu web ou le référencement dans ta réponse.\nN'inclus pas de conclusion dans te texte. \nEsssaye de parler de faits intéressants et pertinents par rapport au sujet.\nTu peux parler du blog ("
                    + openAI_config.blogName
                    + ")pour lequel tu travailles.\nLe texte doit comporter au moins 160 mots.\nTu peux réécrire/itérer jusqu'à ce que ces conditions soient remplies.\nDivise le texte en paragraphes de 20 à 45 mots.\nSeuls les noms propres doivent être en majuscules.\nIl ne doit y avoir aucune faute de grammaire ou d'orthographe. Répète le processus jusqu'à ce que la grammaire et l'orthographe soient parfaites."
                )
                promptUser = "Optimise ce texte \n" + txt
            else:
                sys.exit(1)
        else:
            if mains_vars.promptLang == "en":
                promptSys = "You're the best SEO copywriter in the world. Regards to the following tasks, here is a list of conditions :\nDon't talk about you or your task\nDon't add any element of the prompt in your answer. \nDon't include untranslated content in the asnwer.\nImprove the text to optimize its SEO ranking.\nAvoid long sentences, try to keep them short.\nDon't mention SEO, marketing, web content creation or ranking in your answer.\nDon't include a conclusion in your response.\nTry to add factual, relevant and interesting facts in the text.\nThe text must be at least 160 words long.\nYou can rewrite/iterate until these conditions are met.\nDivide the text into paragraphs of 20 to 45 words long.\nOnly proper nouns should be capitalized.\nTheir shouldn't been any grammar or spelling mistakes. Repeat the process untill grammar and spelling are perfects."
                promptUser = "Optimize that text : \n" + txt
            elif mains_vars.promptLang == "fr":
                promptSys = "Tu es le meilleur rédacteur SEO au monde. Concernant les tâches suivantes, voici une liste de conditions :\nNe parlez pas de toi ou de ta tâche.\nN'ajoute aucun élément de l'énoncé dans ta réponse.\nNe répète pas le contenu original non traduit dans la réponse.\nAméliore le texte pour optimiser son classement SEO.\nÉvite les phrases longues, essaie de les garder courtes.\nN'évoque pas la rédaction SEO, le marketing, la création de contenu web ou le référencement dans ta réponse.\nN'inclus pas de conclusion dans le text. \nEsssaye de parler de faits intéressants et pertinents par rapport au sujet.\nLe texte doit comporter au moins 160 mots.\nTu peux réécrire/itérer jusqu'à ce que ces conditions soient remplies.\nDivise le texte en paragraphes de 20 à 45 mots.\nSeuls les noms propres doivent être en majuscules.\nIl ne doit y avoir aucune faute de grammaire ou d'orthographe. Répète le processus jusqu'à ce que la grammaire et l'orthographe soient parfaites."
                promptUser = "Optimise ce texte \n" + txt
            else:
                sys.exit(1)

    hasBeenDone = False
    while not hasBeenDone:
        try:
            completion = openai.ChatCompletion.create(
                model=openAI_config.model_engine_text,
                messages=[
                    {"role": "system", "content": promptSys},
                    {"role": "user", "content": promptUser},
                ],
                n=1,
                stop=None,
                presence_penalty=(openAI_config.presence_penalty),
                frequency_penalty=openAI_config.frequency_penalty,
                temperature=openAI_config.modelTemp,
            )
            hasBeenDone = True
            text = completion.choices[0].message["content"]
            text = sublimeParagraph(text)
            text = createParagraphs(text)

            return text

        except openai.error.RateLimitError:
            custom_log(
                "makeAnApiCall_forContentOptimization -  RateLimitError nb "
                + str(nbOfRateLimitError)
                + " -->  sleep 10 sec",
                3,
                10,
            )
        except openai.error.APIError:
            custom_log(
                "makeAnApiCall_forContentOptimization -  APIError -->  sleep 10 sec",
                3,
                10,
            )
        except openai.error.InvalidRequestError as e:
            custom_log(
                "makeAnApiCall_forContentOptimization -  InvalidRequestError : \n " + e,
                3,
                0,
            )
            txt = txt[:-20]
        except AttributeError as e:
            custom_log(
                "makeAnApiCall_forContentOptimization -  AttributeError  :  " + str(e),
                3,
                0,
            )
        except openai.error.Timeout as e:
            custom_log(
                "makeAnApiCall_forContentOptimization -  Timeout Error -->  sleep 5 sec",
                3,
                5,
            )
        except openai.error.ServiceUnavailableError as e:
            custom_log(
                "makeAnApiCall_forContentOptimization -  ServiceUnavailableError -->  sleep 2 sec",
                3,
                2,
            )
        except Exception as e:
            custom_log(
                "makeAnApiCall_forContentOptimization - OTHER ERROR (not handled)"
                + str(e),
                4,
                0,
            )
            sys.exit(1)

    return txt


def makeAnApiCall_Traduction_simple(
    txt,
    lang,
    hasToUseModel2=False,
    tokens=openAI_config.tokenLimit,
    isForShopifyBulkTrad=False,
):

    mains_vars.hasCreatedContent = True

    keepTechnicalEnglsihTerms = False
    if openAI_config.blogName == "CGEN Web Development":
        keepTechnicalEnglsihTerms = True
        specialPromptRequest = "except technic or IT-specific terms in (Don't translate those, keep those in English)\n"
        specialPromptRequest2 = "\n(Max priority requirement : Use technic or IT-specific terms in English. Don't translate those)\n"

    if hasToUseModel2:
        model_engine_toUse = openAI_config.model_engine_text_2
    else:
        model_engine_toUse = openAI_config.model_engine_text

    # no need to translate size (used for wp products variations)
    if txt.lower() in [
        "s",
        "xs",
        "m",
        "l",
        "xl",
        "xxl",
        "xxxl",
        "2xl",
        "3xl",
        "4xl",
        "5xl",
    ]:
        return txt

    lang = getLangLonger(lang)

    if isForShopifyBulkTrad:
        promptSys = "You're the best translator machine in the world. Regards to the following tasks, here is a list of conditions :\nDon't talk about you or your task\nDon't add any element of the prompt in your answer. \nDon't include untranslated content in the answer.\nDon't add any extra commentary\nKeep the original untranslated website name (La Porte Du Bonheur).\nIf you're given html content, keep the same html format as the original content, but remove any <strong> or <a> tags.\n Only translate the inner text content while keeping the same html/paragraphs structure.\n "
    elif keepTechnicalEnglsihTerms:
        promptSys = "You're the best translator machine in the world. Regards to the following tasks, here is a list of conditions :\nDon't talk about you, your task or my prompt.\nDon't add any extra commentary\nCritical requirement : Keep technic or IT-specific terms in English, don't translate those.\n Iterate until those requirements are met."
    else:
        promptSys = "You're the best translator machine in the world. Regards to the following tasks, here is a list of conditions :\nDon't talk about you or your task\nDon't add any element of the prompt in your answer.\nDon't include untranslated content in the answer\nDon't add any extra commentary\nKeep the original untranslated website name.\nIf you're given html content, keep the same html format as the original content.\nTake on an informative, positive and energetic tone.\nUse a simple level of language, avoiding too long sentences andnot often used words.\nThe translation have to sounds natural for a native speaker and be written with a natural grammar.\n"

    if mains_vars.bookDoc == None and keepTechnicalEnglsihTerms:
        promptUser = (
            "(Critical requirement : Keep technic or IT-specific terms in English, don't translate those.\n)"
            + "Translate the following text from English to "
            + lang
            + ", making the translation sounds natural for a native speaker : \n\n"
            + txt
        )

    else:
        if mains_vars.promptLang == "en":
            promptUser = (
                "Translate the following text from English to "
                + lang
                + ", making the translation sounds natural for a native speaker : \n\n"
                + txt
            )
        elif mains_vars.promptLang == "fr":
            promptUser = (
                "Translate the following text from French to "
                + lang
                + ", making the translation sounds natural for a native speaker  : \n\n"
                + txt
            )

    hasBeenDone = False
    while not hasBeenDone:
        try:
            completion = openai.ChatCompletion.create(
                model=model_engine_toUse,
                messages=[
                    {"role": "system", "content": promptSys},
                    {"role": "user", "content": promptUser},
                ],
                n=1,
                stop=None,
                # echo=False,
                presence_penalty=(openAI_config.presence_penalty),
                frequency_penalty=openAI_config.frequency_penalty,
                temperature=openAI_config.modelTemp,
            )
            hasBeenDone = True
            text = completion.choices[0].message["content"]
            text = sublimeParagraph(text)
            return text

        except openai.error.RateLimitError:
            custom_log(
                "makeAnApiCall_Traduction_simple -  RateLimitError nb "
                + str(nbOfRateLimitError)
                + " -->  sleep 10 sec",
                3,
                10,
            )
        except openai.error.APIError as e:
            custom_log(
                "makeAnApiCall_Traduction_simple -  APIError : {e} -->  sleep 10 sec",
                3,
                10,
            )
        except openai.error.InvalidRequestError as e:
            custom_log(
                "makeAnApiCall_Traduction_simple -  InvalidRequestError : \n " + e, 3, 0
            )
            txt = txt[:-20]
        except AttributeError as e:
            custom_log(
                "makeAnApiCall_Traduction_simple -  AttributeError  :  " + str(e), 3, 0
            )
        except openai.error.Timeout as e:
            custom_log(
                "makeAnApiCall_Traduction_simple -  Timeout Error -->  sleep 5 sec",
                3,
                5,
            )
        except openai.error.ServiceUnavailableError as e:
            custom_log(
                "makeAnApiCall_Traduction_simple -  ServiceUnavailableError -->  sleep 2 sec",
                3,
                2,
            )
        except Exception as e:
            custom_log(
                "makeAnApiCall_Traduction_simple - OTHER ERROR (not handled)" + str(e),
                4,
                0,
            )
            sys.exit(1)

    return txt


def makeAnApiCall_Traduction_wpProduct(
    txt, productName, lang, tokens=openAI_config.tokenLimit
):

    lang = getLangLonger(lang)

    promptSys = (
        "You're the best translator machine in the world. Regards to the following tasks, here is a list of conditions :\nDon't talk about you or your task\nDon't add any element of the prompt in your answer. \nDon't include untranslated content in the asnwer.\nKeep the paragraphs structure.\nKeep the original untranslated website name.\nIf you're given html content, keep the same html format as the original content.\nHere is the product name to use "
        + productName
    )

    promptUser = (
        "Translate the following text from English to " + lang + " : \n\n" + txt
    )

    hasBeenDone = False
    while not hasBeenDone:
        try:
            completion = openai.ChatCompletion.create(
                model=openAI_config.model_engine_text,
                messages=[
                    {"role": "system", "content": promptSys},
                    {"role": "user", "content": promptUser},
                ],
                n=1,
                stop=None,
                presence_penalty=(openAI_config.presence_penalty),
                frequency_penalty=openAI_config.frequency_penalty,
                temperature=openAI_config.modelTemp,
            )
            hasBeenDone = True
            text = completion.choices[0].message["content"]
            text = createParagraphs(text)
            debugCntTradTasks_minus()
            text = sublimeParagraph(text)

            return text

        except openai.error.RateLimitError:
            custom_log(
                "makeAnApiCall_Traduction_wpProduct -  RateLimitError nb "
                + str(nbOfRateLimitError)
                + " -->  sleep 10 sec",
                3,
                10,
            )
        except openai.error.APIError:
            custom_log(
                "makeAnApiCall_Traduction_wpProduct -  APIError : {e} -->  sleep 10 sec",
                3,
                10,
            )
        except openai.error.InvalidRequestError as e:
            custom_log(
                "makeAnApiCall_Traduction_wpProduct -  InvalidRequestError : \n " + e,
                3,
                0,
            )
            txt = txt[:-20]
        except AttributeError as e:
            custom_log(
                "makeAnApiCall_Traduction_wpProduct -  AttributeError  :  " + str(e),
                3,
                0,
            )
        except openai.error.Timeout as e:
            custom_log(
                "makeAnApiCall_Traduction_wpProduct -  Timeout Error -->  sleep 5 sec",
                3,
                5,
            )
        except openai.error.ServiceUnavailableError as e:
            custom_log(
                "makeAnApiCall_Traduction_wpProduct -  ServiceUnavailableError -->  sleep 2 sec",
                3,
                2,
            )
        except Exception as e:
            custom_log(
                "makeAnApiCall_Traduction_wpProduct - OTHER ERROR (not handled)"
                + str(e),
                4,
                0,
            )
            sys.exit(1)

    return txt
