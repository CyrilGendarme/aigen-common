noTopicHaveStaticChapters = False


mainPath_base = "C:\\Users\\cyril\\Desktop\\articles de blog\\AiGen\\"

mainPath = ""
imagesCollectionPath = ""
jar_file = mainPath_base + "\\vignetteCreator.jar"  #TODO : à terme, en avoir un spécifique pour chaque site
themeTxtFile = ""
productsListTxtFile = ""
productsDoc = ""

productsListTxtFile = "C:\\Users\\cyril\\Desktop\\produits\\AIGEN list.txt"
productsDoc = "C:\\Users\\cyril\\Desktop\\produits\\AIGEN products.docx"
site = ""
livresPath="C:\\Users\\cyril\\Desktop\\livres\\EN COURS\\AI translated\\"

def setPaths(website):
    global mainPath
    global imagesCollectionPath
    global jar_file
    global themeTxtFile
    global site
    
    site = website
    mainPath = mainPath_base + website + "\\"
    imagesCollectionPath = mainPath + "imagesCollection\\"
    themeTxtFile = mainPath + "thème.txt"


