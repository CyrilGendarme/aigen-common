import threading
import time

# appContentDir = "/home/gendarmc/Documents/AiGen/"
# pathToBookDir = "/home/gendarmc/Documents/livres/EN COURS/AI translated/"
appContentDir = "/home/rdpuser/Documents/AiGen"
pathToBookDir = "/home/gendarmc/Documents/livres/EN COURS/AI translated/"
# appContentDir = "C:/Users/User/Desktop/articles de blog/AiGen"
# pathToBookDir = "C:/Users/User/Desktop/Livres/EN COURS/AI translated"

chaptersList_list = []
topic_list = []
title_list = []
chaptersStaticFile = ""
contentThreads = []
openAiRequestCnt = 0
topics = []

listOfRadioButtonVar = []
listOfSelectedChapters = []
listOfSelectedCollections = []
listOfSelectedTags = []
hasStaticChapters = False
hasToUseTemplate = False
hasCollectionImages = False

selectedWebsite = ""

hasCollectionImage = False
hasImages = False
hasToAddQA = False
hasToTalkAboutBrand = True
featuredProductHasOverlay = False
featuredProductSlug = ""

promptLang = "en"

bookDoc = None

hasCreatedContent = False

def resetmains_vars():
    global chaptersList_list
    global topic_list
    global title_list
    global chaptersStaticFile
    global contentThreads
    global openAiRequestCnt
    global topics

    global listOfRadioButtonVar
    global listOfSelectedChapters
    global listOfSelectedCollections
    global listOfSelectedTags
    global hasStaticChapters
    global hasToUseTemplate
    global hasCollectionImages

    global selectedWebsite

    global hasCollectionImage
    global hasImages
    global hasToAddQA
    global hasToTalkAboutBrand
    global featuredProductHasOverlay
    global featuredProductSlug

    global promptLang

    chaptersList_list = []
    topic_list = []
    title_list = []
    chaptersStaticFile = ""
    # chaptersTemaplateFile = ""
    contentThreads = []
    openAiRequestCnt = 0
    topics = []

    listOfRadioButtonVar = []
    listOfSelectedChapters = []
    listOfSelectedCollections = []
    listOfSelectedTags = []
    hasStaticChapters = False
    hasToUseTemplate = False
    hasCollectionImages = False

    selectedWebsite = ""

    hasCollectionImage = False
    hasImages = False
    hasToAddQA = False
    hasToTalkAboutBrand = True
    featuredProductHasOverlay = False
    featuredProductSlug = ""

    promptLang = "en"


def thread_debug():
    global contentThreads
    while True:
        for thread in contentThreads:
            print(thread.name)
        print("Running threads:", len(contentThreads) + "\n\n\n")
        time.sleep(5)


def debugPrintThreads():
    thread = threading.Thread(target=thread_debug)
    thread.start()
