import docx
import os
import content_creation.openAI.openAI_config as openAI_config
import content_publishing.wordpress_mgmt as wordpress_mgmt
import mains.mains_vars as mains_vars
import sites_config.actual_config as actual_config
import sites_config.BELGAE as BELGAE
import sites_config.CGEN as CGEN
import sites_config.INVITE as INVITE
import sites_config.LIVRE_TRAD as LIVRE_TRAD
import sites_config.LPDB as LPDB
import sites_config.MINIMAL as MINIMAL
import sites_config.SENSEI_EDITIONS as SENSEI_EDITIONS

def doTasks(website):

    if website == "LPDB":
        openAI_config.imageStyle = LPDB.imageStyle
        openAI_config.txtAuthorStyle = LPDB.txtAuthorStyle
        openAI_config.titlePrompt = LPDB.titlePrompt
        openAI_config.introPrompt = LPDB.introPrompt
        openAI_config.chapterPrompt = LPDB.chapterPrompt
        openAI_config.chapterContentPrompt = LPDB.chapterContentPrompt
        openAI_config.addListPrompt = LPDB.addListPrompt
        openAI_config.tableOfContent = LPDB.tableOfContent
        openAI_config.textOptimization = LPDB.textOptimization
        openAI_config.blogName = LPDB.blogName
        openAI_config.fullContentPrompt = LPDB.fullContentPrompt
        wordpress_mgmt.langs = ["fr"]
        mains_vars.hasCollectionImage = LPDB.hasCollectionImage
        mains_vars.hasImages = LPDB.hasImages
        mains_vars.promptLang = LPDB.promptLang
        mains_vars.hasToTalkAboutBrand = LPDB.hasToTalkAboutBrand
        mains_vars.use_v2_slugs = LPDB.use_v2_slugs

    elif website == "BELGAE":
        pathToConfigFile = os.path.join(mains_vars.appContentDir, "BELGAE", "_config.txt")
        openAI_config.imageStyle = BELGAE.imageStyle
        openAI_config.txtAuthorStyle = BELGAE.txtAuthorStyle
        openAI_config.titlePrompt = BELGAE.titlePrompt
        openAI_config.introPrompt = BELGAE.introPrompt
        openAI_config.chapterPrompt = BELGAE.chapterPrompt
        openAI_config.chapterContentPrompt = BELGAE.chapterContentPrompt
        openAI_config.addListPrompt = BELGAE.addListPrompt
        openAI_config.tableOfContent = BELGAE.tableOfContent
        openAI_config.textOptimization = BELGAE.textOptimization
        openAI_config.blogName = BELGAE.blogName

        wordpress_mgmt.urls = BELGAE.urls
        wordpress_mgmt.langs = BELGAE.langs
        wordpress_mgmt.imageHolderUrl = BELGAE.imageHolderUrl
        wordpress_mgmt.baseUrl = BELGAE.baseUrl

        mains_vars.hasCollectionImage = BELGAE.hasCollectionImage
        mains_vars.hasImages = BELGAE.hasImages
        mains_vars.hasToTalkAboutBrand = BELGAE.hasToTalkAboutBrand
        mains_vars.featuredProductHasOverlay = BELGAE.featuredProductHasOverlay

        mains_vars.promptLang = BELGAE.promptLang
        mains_vars.use_v2_slugs = BELGAE.use_v2_slugs

    elif website == "CGEN":
        pathToConfigFile = os.path.join(mains_vars.appContentDir, "CGEN", "_config.txt")
        openAI_config.imageStyle = CGEN.imageStyle
        openAI_config.txtAuthorStyle = CGEN.txtAuthorStyle
        openAI_config.titlePrompt = CGEN.titlePrompt
        openAI_config.introPrompt = CGEN.introPrompt
        openAI_config.chapterPrompt = CGEN.chapterPrompt
        openAI_config.chapterContentPrompt = CGEN.chapterContentPrompt
        openAI_config.addListPrompt = CGEN.addListPrompt
        openAI_config.tableOfContent = CGEN.tableOfContent
        openAI_config.textOptimization = CGEN.textOptimization
        openAI_config.blogName = CGEN.blogName

        wordpress_mgmt.urls = CGEN.urls
        wordpress_mgmt.langs = CGEN.langs
        wordpress_mgmt.imageHolderUrl = CGEN.imageHolderUrl
        wordpress_mgmt.baseUrl = CGEN.baseUrl

        mains_vars.hasCollectionImage = CGEN.hasCollectionImage
        mains_vars.hasImages = CGEN.hasImages
        mains_vars.hasToTalkAboutBrand = CGEN.hasToTalkAboutBrand
        mains_vars.featuredProductHasOverlay = CGEN.featuredProductHasOverlay

        mains_vars.promptLang = CGEN.promptLang
        mains_vars.use_v2_slugs = CGEN.use_v2_slugs

    elif website == "MINIMAL":
        pathToConfigFile = os.path.join(mains_vars.appContentDir, "MINIMAL", "_config.txt")
        openAI_config.imageStyle = MINIMAL.imageStyle
        openAI_config.txtAuthorStyle = MINIMAL.txtAuthorStyle
        openAI_config.titlePrompt = MINIMAL.titlePrompt
        openAI_config.introPrompt = MINIMAL.introPrompt
        openAI_config.chapterPrompt = MINIMAL.chapterPrompt
        openAI_config.chapterContentPrompt = MINIMAL.chapterContentPrompt
        openAI_config.addListPrompt = MINIMAL.addListPrompt
        openAI_config.tableOfContent = MINIMAL.tableOfContent
        openAI_config.textOptimization = MINIMAL.textOptimization
        openAI_config.blogName = MINIMAL.blogName

        wordpress_mgmt.urls = MINIMAL.urls
        wordpress_mgmt.langs = MINIMAL.langs
        wordpress_mgmt.imageHolderUrl = MINIMAL.imageHolderUrl
        wordpress_mgmt.baseUrl = MINIMAL.baseUrl

        mains_vars.hasCollectionImage = MINIMAL.hasCollectionImage
        mains_vars.hasImages = MINIMAL.hasImages
        mains_vars.hasToTalkAboutBrand = MINIMAL.hasToTalkAboutBrand
        mains_vars.featuredProductHasOverlay = MINIMAL.featuredProductHasOverlay
        mains_vars.featuredProductSlug = MINIMAL.featuredProductSlug

        mains_vars.promptLang = MINIMAL.promptLang
        mains_vars.use_v2_slugs = MINIMAL.use_v2_slugs
        
    elif website == "SENSEI_EDITIONS":
        pathToConfigFile = os.path.join(mains_vars.appContentDir, "SENSEI_EDITIONS", "_config.txt")
        openAI_config.imageStyle = SENSEI_EDITIONS.imageStyle
        openAI_config.txtAuthorStyle = SENSEI_EDITIONS.txtAuthorStyle
        openAI_config.titlePrompt = SENSEI_EDITIONS.titlePrompt
        openAI_config.introPrompt = SENSEI_EDITIONS.introPrompt
        openAI_config.chapterPrompt = SENSEI_EDITIONS.chapterPrompt
        openAI_config.chapterContentPrompt = SENSEI_EDITIONS.chapterContentPrompt
        openAI_config.addListPrompt = SENSEI_EDITIONS.addListPrompt
        openAI_config.tableOfContent = SENSEI_EDITIONS.tableOfContent
        openAI_config.textOptimization = SENSEI_EDITIONS.textOptimization
        openAI_config.blogName = SENSEI_EDITIONS.blogName

        wordpress_mgmt.urls = SENSEI_EDITIONS.urls
        wordpress_mgmt.langs = SENSEI_EDITIONS.langs
        wordpress_mgmt.imageHolderUrl = SENSEI_EDITIONS.imageHolderUrl
        wordpress_mgmt.baseUrl = SENSEI_EDITIONS.baseUrl

        mains_vars.hasCollectionImage = SENSEI_EDITIONS.hasCollectionImage
        mains_vars.hasImages = SENSEI_EDITIONS.hasImages
        mains_vars.hasToTalkAboutBrand = SENSEI_EDITIONS.hasToTalkAboutBrand
        mains_vars.featuredProductHasOverlay = SENSEI_EDITIONS.featuredProductHasOverlay
        
        mains_vars.promptLang = SENSEI_EDITIONS.promptLang

        mains_vars.use_v2_slugs = SENSEI_EDITIONS.use_v2_slugs

    elif website == "INVITE":
        openAI_config.imageStyle = INVITE.imageStyle
        openAI_config.txtAuthorStyle = INVITE.txtAuthorStyle
        openAI_config.titlePrompt = INVITE.titlePrompt
        openAI_config.introPrompt = INVITE.introPrompt
        openAI_config.chapterPrompt = INVITE.chapterPrompt
        openAI_config.chapterContentPrompt = INVITE.chapterContentPrompt
        openAI_config.addListPrompt = INVITE.addListPrompt
        openAI_config.tableOfContent = INVITE.tableOfContent
        openAI_config.textOptimization = INVITE.textOptimization
        openAI_config.blogName = INVITE.blogName

        wordpress_mgmt.urls = INVITE.urls
        wordpress_mgmt.langs = INVITE.langs
        wordpress_mgmt.imageHolderUrl = INVITE.imageHolderUrl
        wordpress_mgmt.baseUrl = INVITE.baseUrl

        mains_vars.hasCollectionImage = INVITE.hasCollectionImage
        mains_vars.hasImages = INVITE.hasImages
        mains_vars.hasToTalkAboutBrand = INVITE.hasToTalkAboutBrand

        mains_vars.promptLang = INVITE.promptLang

    elif website == "VIN":
        return False

    elif website == "LIVRE TRAD":
        # Find the first .docx file in the book src dir

        directory_path = os.path.join(mains_vars.pathToBookDir, "src")
        files_in_directory = os.listdir(directory_path)
        docx_file = None
        for file in files_in_directory:
            if file.endswith(".docx"):
                docx_file = os.path.join(directory_path, file)
                break

        if docx_file:
            mains_vars.bookDoc = docx.Document(docx_file)

        actual_config.mainPath = mains_vars.pathToBookDir
        wordpress_mgmt.langs = LIVRE_TRAD.langs
        mains_vars.promptLang = LIVRE_TRAD.promptLang

    if website not in ["LPDB", "LIVRE TRAD", "INVITE"]:
        with open(pathToConfigFile, "r") as file:
            config_data = file.readlines()
        for line in config_data:
            key, value = line.strip().split(" = ")
            if key == "password":
                wordpress_mgmt.password = value
            elif key == "user":
                wordpress_mgmt.user = value

        wordpress_mgmt.initWpMgmt()

    return True
