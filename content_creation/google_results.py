import os
import random
import time

import requests
from bs4 import BeautifulSoup
from googlesearch import get_random_user_agent, search

import sites_config.actual_config as actual_config
from helpers.debugging import log_error

# Done to avoid too much unrelated websites
nb_domains_to_check = 15

# No outbound links to those bitches
listOfWebsitesToAvoid = [
    "amazon",
    "cdiscount",
    "synonymo",
    "booking",
    "xbox.com",
    "gettyimages",
    "shutterstock",
    "babelio",
    "etsy",
    "facebook",
    "instagram",
    "twitter",
    "reverso",
    "Cloudfare",
    "403",
    "ERROR",
    "Firewall",
    "Denied",
    "quora",
    "reddit",
    "walmart",
    "yahoo",
    "medium",
    "francetvinfo",
    "lefigaro",
    "lemonde",
    "over-blog",
    "t.me",
]


ltd_dict = {
    "en": "com",
    "pt": "br",
    "sv": "se",
    "zh": "cn",
    "ja": "jp",
    "ko": "kr",
    "da": "dk",
    "ct": "cat",
}

good_lang_dict = {
    "sv": "se",
    "zh": "cn",
    "ja": "jp",
    "ko": "kr",
    "da": "dk",
    "ct": "cat",
}


def getLtdFromLang(lang):
    if lang in ltd_dict:
        return ltd_dict[lang]
    else:
        return lang


def getGoodLang(lang):
    if lang in good_lang_dict:
        return good_lang_dict[lang]
    else:
        return lang


# We'llc build our custom user agents
user_agents = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/97.0.4692.71 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/95.0.4638.69 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/94.0.4606.61 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/93.0.4577.82 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.212 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.114 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.182 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.141 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.111 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.121 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.105 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.116 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/81.0.4044.138 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.163 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/79.0.3945.79 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.108 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/77.0.3865.120 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/76.0.3809.132 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.142 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/74.0.3729.169 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/73.0.3683.121 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/72.0.3626.121 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/71.0.3578.98 Safari/537.36",
]

language_to_user_agent = {
    "en": "en-US",
    "ko": "ko-KR",
    "lt": "lt-LT",
    "es": "es-ES",
    "ru": "ru-RU",
    "lv": "lv-LV",
    "fr": "fr-FR",
    "uk": "uk-UA",
    "hu": "hu-HU",
    "de": "de-DE",
    "tr": "tr-TR",
    "no": "no-NO",
    "pt": "pt-PT",
    "af": "af",
    "pl": "pl-PL",
    "it": "it-IT",
    "id": "id-ID",
    "ro": "ro-RO",
    "nl": "nl-NL",
    "ca": "ca",
    "sk": "sk",
    "zh": "zh-CN",
    "da": "da-DK",
    "fi": "fi-FI",
    "ja": "ja-JP",
    "hr": "hr-HR",
    "sv": "sv-SE",
    "ct": "ca-ES",
    "id": "id-ID",
    "ua": "uk-UA",
    "za": "en-ZA",
}


def getRandomUserAgent(lang):

    firstPart = random.choice(user_agents)
    tokens = firstPart.split(")", 1)
    stringValue = tokens[0] + "; " + language_to_user_agent[lang] + ")" + tokens[1]

    bytesValue = stringValue.encode("utf-8")

    return bytesValue


def get_website_language(url):
    try:
        response = requests.get(url)

        if response is not None:
            language = response.headers.get("Content-Language", "")

            if not language:
                soup = BeautifulSoup(response.content, "html.parser")
                lang_attr = soup.html.get("lang", "")
                return lang_attr

            return language

        else:
            return ""

    except Exception as e:
        return ""


def magnifyURL(title):
    title = title.replace("https://", "")
    title = title.replace("http://", "")
    title = title.split("/")[0]
    title = "https://" + title
    return title


def getgoogle_results(query, lang, cnt):

    pathBase = os.path.join(actual_config.mainPath, str(cnt))
    pathOutboundLinks = pathBase + "outboundLinks_" + lang + ".txt"

    log_error("S - google results started for : " + lang)

    line_count = 0
    with open(pathOutboundLinks, "r") as file:
        for line in file:
            line_count += 1
    if line_count > 2:
        log_error("F - google results finished for : " + lang)
        return

    user_agent = getRandomUserAgent(lang)
    ltd = getLtdFromLang(lang)

    # defaults values (unset) : num=10, stop=None, pause=2.0, country='', extra_params={}, user_agent=None, verify_ssl=True
    mySearch = search(
        query,
        num=10,
        country=ltd,
        stop=nb_domains_to_check,
        lang=ltd,
        user_agent=user_agent,
    )

    good_results = []

    for result, url_base in enumerate(mySearch, start=1):

        magnify_url = magnifyURL(url_base)

        if any(
            keyword.lower() in magnify_url.lower() for keyword in listOfWebsitesToAvoid
        ):
            continue

        website_language = get_website_language(magnify_url)
        # if ( not ( lang in website_language.lower() or website_language == "") ):
        if not (lang in website_language.lower()):
            continue

        good_results.append(url_base)

        # Sleep delay found by try-error. Help avoiding to get flagged by Google
        time.sleep(random.uniform(0.1, 0.25))

    minVal = min(2, len(good_results))
    maxVal = min(4, len(good_results))
    random_indexes = random.sample(
        range(len(good_results)), random.randint(minVal, maxVal)
    )

    for good_result in [good_results[i] for i in random_indexes]:
        with open(pathOutboundLinks, "a") as file:
            file.write(good_result + "\n")

    log_error("F - google results finished for : " + lang)
