import threading
import time

from helpers.debugging import custom_log

# appContentDir = "/home/gendarmc/Documents/AiGen/"
# pathToBookDir = "/home/gendarmc/Documents/livres/EN COURS/AI translated/"
# appContentDir = "/home/rdpuser/Documents/AiGen"
# pathToBookDir = "/home/gendarmc/Documents/livres/EN COURS/AI translated/"
appContentDir = "C:/Users/User/Desktop/articles de blog/AiGen"
pathToBookDir = "C:/Users/User/Desktop/Livres/EN COURS/AI translated"

chaptersList_list = []
topic_list = []
title_list = []
chaptersStaticFile = ""
contentThreads = []
topics = []
listOfSelectedChapters = []  # used for collection images

hasStaticChapters = False
hasToUseTemplate = False
hasCollectionImages = False

hasCollectionImage = False
hasImages = False
hasToTalkAboutBrand = True
featuredProductHasOverlay = False
featuredProductSlug = ""

promptLang = "en"
use_v2_slugs = False

bookDoc = None

hasCreatedContent = False

all_topics_already_finished = True


def resetmains_vars():
    global chaptersList_list
    global topic_list
    global title_list
    global chaptersStaticFile
    global contentThreads
    global topics
    global listOfSelectedChapters

    global hasStaticChapters
    global hasToUseTemplate
    global hasCollectionImages

    global hasCollectionImage
    global hasImages
    global hasToTalkAboutBrand
    global featuredProductHasOverlay
    global featuredProductSlug

    global promptLang
    global use_v2_slugs

    global bookDoc

    global all_topics_already_finished

    chaptersList_list = []
    topic_list = []
    title_list = []
    chaptersStaticFile = ""
    contentThreads = []
    topics = []
    listOfSelectedChapters = []

    hasStaticChapters = False
    hasToUseTemplate = False
    hasCollectionImages = False

    hasCollectionImage = False
    hasImages = False
    hasToTalkAboutBrand = True
    featuredProductHasOverlay = False
    featuredProductSlug = ""

    promptLang = "en"
    use_v2_slugs = False

    bookDoc = None

    all_topics_already_finished = True
