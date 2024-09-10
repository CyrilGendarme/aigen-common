import os
import sys

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)

import urllib.request

import requests
from bs4 import BeautifulSoup

import content_creation.openAI.openAI_text as openAI_text
import sites_config.actual_config as actual_config
from content_creation.linkedList_textParts import *
from content_creation.openAI.openAI_text import *
from content_creation.topic import *
from helpers.files_mgmt import *
from helpers.images_mgmt import *
from helpers.langs_dictionnaries import *
from helpers.strings_magnifier import *


# Load a list of product ids from a local file
def getListOfProdIds(directoryCnt):
    pathBase = os.path.join(actual_config.mainPath, str(directoryCnt))
    path = os.path.join(pathBase, "product.txt")
    idList = readlLines_inTxtFile(path)

    if len(idList) == 0:
        return None

    return idList


# Used for outbound links section generation
def getPageTitleFromUrl(url):
    try:
        if url.endswith("\n"):
            url = url[:-1]
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.find("title").text
        return title
    except Exception:
        return "ERROR GET TITLE"


class articleMgmt:
    def debug_getContent(self):
        return self.body_html

    title = ""
    body_html = ""
    contentForBestTagsFinding = ""  # used to find best tags, set for shopify only
    chaptersList = []
    imageAddedCnt = 0
    vignetteUrl = ""
    directoryCnt = 0
    lastBaliseNum = 0
    bookDocument = None
    bookChapterList = []
    hasProducts = True

    def setDirectoryCnt(self, directoryCnt):
        self.directoryCnt = directoryCnt
        pathBase = os.path.join(actual_config.mainPath, str(self.directoryCnt))
        path = os.path.join(pathBase, "product.txt")
        idList = readlLines_inTxtFile(path)
        if len(idList) == 0:
            self.hasProducts = False

    def setTitle(self, title):
        title = noCarriageReturnAtEnd(title)
        self.title = title

    def setChaptersList(self, chaptersList):
        self.chaptersList = chaptersList

    def setCategorieId(self, categorieId):
        self.categorieId = categorieId

    def setLang(self, lang):
        self.lang = changeSomeExtension_2(lang)

    def getLang(self):
        return self.lang

    def createUrlSlug(self, _topic):
        _topic.replace(" ", "-")
        _topic.replace("?", "")
        _topic.replace("!", "")
        _topic.replace("'", " ")
        _topic.replace("´", " ")
        _topic.replace("?", "")
        _topic = _topic.lower()
        self.urlSlug = _topic

    def setBookDocument(self, doc):
        self.bookDocument = doc

    def setContentForBestTagsFinding(self, intro, _chaptersList=None):
        if _chaptersList == None:
            _chaptersList = self.chaptersList
        self.contentForBestTagsFinding = intro
        for chapter in _chaptersList:
            self.contentForBestTagsFinding = (
                self.contentForBestTagsFinding
                + "\n"
                + removeXbeforeChapterTitle(chapter)
                + ". "
            )

    def generate_linkTitle(self, title):
        fullLang = getLangLonger(self.lang)
        prompt = (
            "Write the ("
            + fullLang
            + ") title of a web link from the title of this web page : "
            + title
            + ". The result must be different from the original and in "
            + fullLang
            + "!"
        )
        txt = openAI_text.makeAnApiCall(prompt, True, True)
        return txt

    def createOutboundLinksSection(self):
        pathBase = os.path.join(actual_config.mainPath, str(self.directoryCnt))
        path1 = os.path.join(pathBase, "outboundLinks_" + changeSomeExtension_inverted_2(self.lang) + ".txt")
        path2 = os.path.join(pathBase, "outboundLinks_common.txt")
        pageUrls = readlLines_inTxtFile(path1) + readlLines_inTxtFile(path2)

        if len(pageUrls) == 0:
            return "<p> </p>"

        toAdd = (
            '<section class="cgen-outboundLinksSection">'
            + dict_outboundLinksSection[self.lang]
            + "<ul>"
        )

        for pageUrl in pageUrls:

            if pageUrl.startswith("/"):
                pageUrl = wordpress_mgmt.baseUrl + "/" / self.lang + pageUrl

            pageUrl = urllib.parse.unquote(pageUrl).strip()
            pageTitle = getPageTitleFromUrl(pageUrl)
            pageTitle = removeLastCharCR(pageTitle)

            linkTitle = removeLastCharCR(
                remove_newline_beginCharacters(self.generate_linkTitle(pageTitle))
            )
            pageTitle = removeLastCharCR(pageTitle)

            if not (
                "404" in pageTitle
                or "403" in pageTitle
                or "Cloudflare" in pageTitle
                or "ERROR" in pageTitle
                or "error" in pageTitle
                or "Error" in pageTitle
                or "Just a moment..." in pageTitle
            ):
                element = (
                    '<li><a href="{0}" target="_blank" title="{1}">{2}</a></li>'.format(
                        pageUrl, linkTitle, pageTitle
                    )
                )
                toAdd += element

        toAdd += "</ul></section>"

        self.body_html += toAdd

    def addContentToBookDocument(self, content, case):

        if case == "i" or case == "c":
            return

        if case == "p":
            # Only add actual paragraph content
            if toc_translations[changeSomeExtension(self.lang)] in content:
                return
            if content in self.chaptersList:
                return
            else:
                self.bookDocument.add_paragraph(content)

        elif case == "1":
            self.bookChapterList.append(content)
            self.bookDocument.add_heading(content, 1)

        elif case == "2":
            self.bookDocument.add_heading(content, 2)

    def addContentToBookDocument_case_p(self, content):

        if toc_translations[changeSomeExtension(self.lang)] in content:
            paragraphCnt = 0
            content = (
                '<br><section class="contentTable_table"><p class="contentTable_title">'
                + toc_translations[changeSomeExtension(self.lang)]
                + "</p>"
            )
            content = removeLastCharCR(content)
            cnt = 0
            for chapter in self.chaptersList:
                paragraphCnt += 1
                chapter = removeLastCharCR(chapter)
                if chapter.startswith("x "):
                    chapter = chapter[2:]
                content += (
                    '<p class="contentTable_elem"><a href="#balise_'
                    + str(cnt)
                    + '">'
                    + str(paragraphCnt)
                    + ". "
                    + chapter
                    + "</a></p>"
                )
                cnt += 1
            if self.hasProducts:
                cnt += 1
                self.lastBaliseNum = cnt
                paragraphCnt += 1
                # content += '<div style="text-align: center;"><a href="#balise_' + str(cnt) + '"><div class="global-button global-button--primary et_pb_button et_pb_button_0 et_pb_bg_layout_light contentTable_btn">' + featured_product_dict[self.lang] + '</div></a></div>'
                content += '<div style="text-align: center;"><a href="#balise_{0}"><div class="btn global-button global-button--primary et_pb_button et_pb_button_0 et_pb_bg_layout_light contentTable_btn">{1}</div></a></div>'.format(
                    cnt, featured_product_dict[changeSomeExtension(self.lang)]
                )
            content += "</section>"

        # FIXME - modif done 03/01/2024 --> à tester si formatage toujours ok
        # content = content.replace("\n\n\n\n", "\n")
        # content = content.replace("\n\n\n", "\n")
        # content = content.replace("\n\n", "\n")
        while content.endswith("\n"):
            content = content[:-1]
        # content = content.replace("\n ", "\n")
        # content = content.replace("\n", "</p><p>")
        # content = content.replace("<p> ", "<p>")

        # maybe
        # content = content.replace("<p> ", "<p>")
        # content = content.replace(" </p>", "</p>")

        return "<p>" + content + "</p>"

    # Method to be overrided
    def getFeaturedProdSectionMainHtml(self, prodId):
        pass

    def createFeaturedProductsSection(self):
        return getListOfProdIds(self.directoryCnt)

    # def postImageAndRetrieveUrl(self, imageName, imagePath):
    #     pass
