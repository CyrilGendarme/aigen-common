import os
import sys

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)

from threading import Thread

import docx

import content_creation.openAI.openAI_config as openAI_config
import content_publishing.wordpress_mgmt as wordpress_mgmt
import mains.mains_vars as mains_vars
from content_creation.google_results import *
from content_creation.linkedList_textParts import *
from content_creation.topic import *
from content_publishing.shopify_mgmt import *
from helpers.files_mgmt import *
from helpers.strings_magnifier import *
from sites_config.actual_config import *

###################################################################
# A Topic is an object containg multiple linked lists for each lang
# Also manage commons images for the posts ########################
###################################################################


def create_outboundLinks(cnt, lang, text):
    if not is_step_achieved(
        os.path.join(actual_config.mainPath, str(cnt), "scheduled_steps"),
        6,  # step 6 = outbound links
    ):
        # create the outbound links section - ok if not working everytime
        # check the number of outbound links already created
        pathOutboundLinks = os.path.join(
            actual_config.mainPath, str(cnt), "outboundLinks_" + lang + ".txt"
        )
        if os.path.exists(pathOutboundLinks):
            with open(pathOutboundLinks, "r") as file:
                line_count = sum(1 for line in file)
        else:
            line_count = 0

        # multiple conditions: no content yet, not a book or specific blogs/websites
        if (
            line_count == 0
            and mains_vars.bookDoc == None
            and openAI_config.blogName != "INVITE"
        ):
            try:
                getgoogle_results(text, lang, cnt)
            except:
                log_error("error in getgoogle_results for " + lang, 3, 0)
                pass


def thread_outboundLinks(cnt, lang, text):
    create_outboundLinks(cnt, lang, text)


def thread_traductionThenAddToGoodLinkedList(
    lang, nodeCnt, text, linked_list, case, cnt
):
    if (
        is_step_achieved(
            os.path.join(actual_config.mainPath, str(cnt), "scheduled_steps"),
            3,  # step 3 = translation
        )
        or linked_list.getTranslationsAlreadyDone()
    ):
        return

    isToc = False

    # TOC
    if "Table des matières" in text or "Table of contents" in text:
        isToc = True
        try:
            text = toc_translations[changeSomeExtension(lang)]
        except:
            print("error in toc_translations for " + lang)
            sys.exit(1)

    # Title
    elif case == "1" or case == "2" or case == "3" or case == "4":
        if lang != mains_vars.promptLang:
            text = makeAnApiCall_Traduction_simple(text, lang)
        text = removeLastCharIfPeriod(text)
        # text = text.replace("\n", " ")
        text = removeFirstCharBlanc_and_ListFormatting(text)
        text = custom_capitalize_text(text, lang)

    # chapter text
    elif case == "p" and not isToc:
        if lang != mains_vars.promptLang:
            text = makeAnApiCall_Traduction_simple(text, lang)
        text = makeSureThatLastCharIsPunc(text)
        text = removeHtmlFormatting(text)
        # text = remove_newline_beginCharacters(text)
        text = removeFirstCharBlanc_and_ListFormatting(text)

    # intro (specific be sure to keep it short)
    elif case == "p-i":
        if lang != mains_vars.promptLang:
            text = makeAnApiCall_Traduction_simple(text, lang)
        text = makeSureThatLastCharIsPunc(text)
        # text = text.replace("\n", " ")
        text = removeHtmlFormatting(text)
        text = removeFirstCharBlanc_and_ListFormatting(text)
        case = "p"

    if mains_vars.bookDoc != None:
        debugCntTradTasks_minus()

    # Require the translated title, so should be done here if the .docx hasn't content yet
    if case == "1":
        create_outboundLinks(cnt, lang, text)

    # text = removeUndeziredHtmlFormatting(text)

    new_node = Node(nodeCnt, text, linked_list, case)
    linked_list.addNode(new_node)


class aTopic:
    def __init__(self, cnt, _topic, categoryId=0):
        self.imagePathsList = []
        self.imageNamesList = []
        self.imagePosList = []
        self.nbOfImageThreadRunning = 0
        self.imageCnt = 0
        self.linked_list = None
        self.nodeCnt = None
        self.imagePath = None
        self.intro = ""
        self.linked_list_ListLangs = []
        self.categoryId = categoryId
        self.cnt = cnt

        for lang in wordpress_mgmt.langs:
            self.linked_list_ListLangs.append(LinkedList(cnt, lang, _topic))

        self.allTranslationsAlreadyDone = True
        for linked_list in self.linked_list_ListLangs:
            if not linked_list.getTranslationsAlreadyDone():
                self.allTranslationsAlreadyDone = False

        # self.nodeCnt=3 #1 = title, 2=intro, 3=table des matières
        self.imagePath = os.path.join(mainPath, str(cnt), "images")

    def setIntro(self, intro):  # used to store topic for bestTags finding
        self.intro = intro

    def getIntro(self):
        return self.intro

    def getCategoryId(self):
        return self.categoryId

    def launchTextNode(self, text, case, nodeCnt):

        cntLinkedList = 0
        for lang in wordpress_mgmt.langs:
            # Check if the docx file doesn't exist or is empty -> if so, create it with translation
            wordDocPath = os.path.join(
                actual_config.mainPath, str(self.cnt), getLangLonger(lang) + ".docx"
            )
            if (
                not os.path.exists(wordDocPath)
                or len(
                    " ".join(
                        [
                            paragraph.text
                            for paragraph in docx.Document(wordDocPath).paragraphs
                        ]
                    )
                )
                == 0
            ):
                thread = Thread(
                    target=thread_traductionThenAddToGoodLinkedList,
                    args=(
                        lang,
                        nodeCnt,
                        text,
                        self.linked_list_ListLangs[cntLinkedList],
                        case,
                        self.cnt,
                    ),
                )
                mains_vars.contentThreads.append(thread)
                thread.start()

            # We still want to create the outbound links section, once per lang/.docx
            else:
                if case == "1":
                    title = docx.Document(wordDocPath).paragraphs[0].text
                    thread = Thread(
                        target=thread_outboundLinks,
                        args=(
                            self.cnt,
                            lang,
                            title,
                        ),
                    )
                    mains_vars.contentThreads.append(thread)
                    thread.start()

            cntLinkedList += 1

    def add_title(self, title):
        title = removeBraces(title)
        self.launchTextNode(title, "1", 0)
        return title

    def getImageDataAndRemove_atPos(self, pos):

        # Wait for all images to be generated
        while self.nbOfImageThreadRunning > 0:
            time.sleep(0.2)

        print(self.imagePosList)

        i = 0
        path = ""
        name = ""
        while i < len(self.imagePosList):
            if self.imagePosList[i] == pos:
                name = self.imageNamesList[i]
                path = self.imagePathsList[i]
                return [name, path]
            i += 1

    def generateListOfImagesForPublishing(self):
        while self.nbOfImageThreadRunning > 0:
            time.sleep(0.2)

        for i in range(len(self.imagePosList)):
            name = self.imageNamesList[i]
            path = self.imagePathsList[i]
            yield [name, path]
