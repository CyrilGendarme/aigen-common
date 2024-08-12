import sys, os

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)

from mains.mains_vars import appContentDir, pathToBookDir

noTopicHaveStaticChapters = False

mainPath = ""
imagesCollectionPath = ""
themeTxtFile = ""
productsListTxtFile = ""
productsDoc = ""
isScheduled = False

# FIXME : for now, osef. To manage when needed
productsListTxtFile = "C:\\Users\\cyril\\Desktop\\produits\\AIGEN list.txt"
productsDoc = "C:\\Users\\cyril\\Desktop\\produits\\AIGEN products.docx"

site = ""
livresPath = pathToBookDir


def setPaths(website, _isScheduled=False):
    global mainPath
    global imagesCollectionPath
    global themeTxtFile
    global site
    global isScheduled
        
    isScheduled = _isScheduled
    site = website
    mainPath = os.path.join(baseApp_dir, website)
    imagesCollectionPath = os.path.join(mainPath, "imagesCollection")
    themeTxtFile = os.path.join(mainPath, "thème.txt")