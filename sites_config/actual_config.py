import sys, os

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)

from mains.mains_vars import appContentDir, pathToBoodDir

noTopicHaveStaticChapters = False

mainPath = ""
imagesCollectionPath = ""
themeTxtFile = ""
productsListTxtFile = ""
productsDoc = ""

productsListTxtFile = "C:\\Users\\cyril\\Desktop\\produits\\AIGEN list.txt"
productsDoc = "C:\\Users\\cyril\\Desktop\\produits\\AIGEN products.docx"
site = ""
livresPath = pathToBoodDir

def setPaths(website):
    global mainPath
    global imagesCollectionPath
    global themeTxtFile
    global site

    site = website
    mainPath = baseApp_dir + website + "\\"
    imagesCollectionPath = mainPath + "imagesCollection\\"
    themeTxtFile = mainPath + "thème.txt"
