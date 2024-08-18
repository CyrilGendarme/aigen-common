import os
import sys

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)

import base64
import json
import shutil

import requests
import shopify
from unidecode import unidecode

import content_creation.openAI.openAI_text
import mains.mains_vars as mains_vars
from content_creation.linkedList_textParts import *
from content_creation.topic import *

# import content_publishing.publish_common as publish_common
from content_publishing.publish_common import *
from helpers.files_mgmt import *
from helpers.images_mgmt import *
from helpers.langs_dictionnaries import *
from helpers.strings_magnifier import *
from mains.mains_vars import appContentDir

# Configure with values read from locally-stored file
API_KEY = ""
PASSWORD = ""
SHOP_NAME = ""
ACCESS_TOKEN = ""
shop_url = ""
api_version = ""
THEME_ID = ""
assetsApiUrl = ""
BLOG_ID = ""
IMAGE_CONTENT_TYPE = "image/jpeg"
IMAGEPATH = ""


def readConfigFile():
    global API_KEY
    global PASSWORD
    global SHOP_NAME
    global ACCESS_TOKEN
    global shop_url
    global api_version
    global THEME_ID
    global assetsApiUrl
    global BLOG_ID
    with open(os.path.join(appContentDir, "_config.txt"), "r") as file:
        config_data = file.readlines()
    for line in config_data:
        key, value = line.strip().split(" = ")
        if key == "API_KEY":
            API_KEY = value
        elif key == "PASSWORD":
            PASSWORD = value
        elif key == "SHOP_NAME":
            SHOP_NAME = value
        elif key == "ACCESS_TOKEN":
            ACCESS_TOKEN = value
        elif key == "shop_url":
            shop_url = value
        elif key == "api_version":
            api_version = value
        elif key == "THEME_ID":
            THEME_ID = int(value)
        elif key == "assetsApiUrl":
            assetsApiUrl = value
        elif key == "BLOG_ID":
            BLOG_ID = int(value)


tags = []


# Only setup the session once, no matter how many times the script is run / imported
hasBeenDone = False


# TODO : workaround to remove once dev achieved
import platform

os_name = platform.system()
if (os_name) == "Linux":
    hasBeenDone = True

if hasBeenDone == False:
    if ACCESS_TOKEN == "":
        readConfigFile()
    shopify.Session.setup(api_key=API_KEY, secret=PASSWORD)
    session = shopify.Session(shop_url, api_version, ACCESS_TOKEN)
    shopify.ShopifyResource.activate_session(session)
    hasBeenDone = True


# TODO : workaround to remove once dev achieved
if (os_name) != "Linux":
    hasBeenDone = True

    # ID of an unpublished post containing all the blog tags (shopify doesn't expose api to directly access these)
    article_id = 606007230799
    article = shopify.Article.find(article_id)
    tags = article.attributes["tags"]
    tags = tags.split(", ")
    tags.remove("porte-bonheur juif")
    tags.remove("Divers")


def finishShopifySession():
    shopify.ShopifyResource.clear_session()


def addImageAsAsset_and_getPublicURL(imageName, imageURL, isLocalFile=False):
    global ACCESS_TOKEN
    global assetsApiUrl

    imageName = unidecode(imageName)
    imageName = imageName.lower()
    imageName = remove_newline_beginCharacters(imageName)
    imageName = replaceAllShittyCharacters(imageName)

    if isLocalFile:
        with open(imageURL, "rb") as image_file:
            webp_data = jpeg_to_webp_local(image_file)

    else:
        webp_data = jpeg_to_webp(imageURL)

    imageName = imageName.replace("  ", "")
    imageName = imageName.replace(":", "_")
    imageName = imageName.replace(" ", "_")
    webp_base64 = base64.b64encode(webp_data).decode()
    dataJson = {
        "asset": {
            "key": "assets/" + imageName + ".webp",
            "attachment": webp_base64,
        }
    }

    nbOfTrials = 0
    hasBeenDone = False
    while hasBeenDone == False:
        response = requests.put(
            assetsApiUrl,
            headers={
                "Content-Type": "application/json",
                "X-Shopify-Access-Token": ACCESS_TOKEN,
            },
            json=dataJson,
        )
        if response.status_code != 200:
            print(f"Erreur lors du téléchargement de l'image : {response.status_code}")
            print(response.text)
            print("image problématique : " + imageName)
            imageName = imageName[:-2]
            nbOfTrials += 1
            if nbOfTrials == 3:
                sys.exit(1)
        else:
            image_src = response.json()["asset"]["public_url"]
            hasBeenDone = True
            return image_src


# 1-1 mapping of collections to promotion images related
def getCollectionSlugFromName(content):
    content = getMainSlugFromURL(content)

    result = "porte-bonheur-" + content

    if content == "alchimie":
        result = "herbes-alchimie"
    elif content == "amulette":
        result = "amulette-porte-bonheur"
    elif content == "bague":
        result = "bague-porte-bonheur"
    elif content == "bannieres":
        result = "banniere-drapeau-et-etendard"
    elif content == "bibliotheque":
        result = "la-bibliotheque-de-la-porte-du-bonheur"
    elif content == "boucles d oreilles":
        result = "boucles-doreilles-porte-bonheur"
    elif content == "bouddhisme":
        result = content
    elif content == "bracelet":
        result = "bracelet-porte-bonheur"
    elif content == "broche":
        result = "broche-porte-bonheur"
    elif content == "calavera":
        result = content
    elif content == "chevaliere":
        result = "chevaliere-porte-bonheur"
    elif content == "christianisme":
        result = "porte-bonheur-chretien"
    elif content == "collier":
        result = "collier-porte-bonheur"
    elif content == "encens":
        result = content
    elif content == "feng shui":
        result = "porte-bonheur-feng-shui"
    elif content == "fer a cheval":
        result = "fer-a-cheval-porte-bonheur"
    elif content == "geometrie sacree":
        result = "geometrie-sacree"
    elif content == "greco romain":
        result = "porte-bonheur-grec-et-romain"
    elif content == "hindouisme":
        result = content
    elif content == "icones":
        result = "icone-religieuse"
    elif content == "islam":
        result = "porte-bonheur-musulman"
    elif content == "judaisme":
        result = "porte-bonheur-juif"
    elif content == "lithothérapie":
        result = content
    elif content == "main de fatma":
        result = "main-de-fatma"
    elif content == "medailles religieuses":
        result = "medaille-religieuse"
    elif content == "meditation yoga":
        result = "yoga-meditation"
    elif content == "nazar":
        result = "nazar-boncuk"
    elif content == "om":
        result = content
    elif content == "paganisme":
        result = "porte-bonheur-paien"
    elif content == "pendentif":
        result = "pendentif-porte-bonheur"
    elif content == "pieces":
        result = "pieces-porte-bonheur"
    elif content == "radiesthesie":
        result = "pendule-de-radiesthesie"
    elif content == "runes":
        result = content
    elif content == "sonotherapie":
        result = content
    elif content == "sorcellerie":
        result = content
    elif content == "trefles":
        result = "sonotherapie"
    elif content == "triskel":
        result = "triskele"
    elif content == "vaudou":
        result = "porte-bonheur-vaudou"
    elif content == "viking":
        result = "symbole-viking"
    elif content == "voyance":
        result = content
    elif content == "zen":
        result = "zen-japonais"

    return result


class articleMgmt(articleMgmt):
    def addContentToHTML(self, content, case):

        if content == "" or content == None or content == " " or content == "\n":
            return

        if mains_vars.hasToUseTemplate == True:
            super().addContentToBookDocument(content, case)

        toAdd = ""

        if case == "p":
            toAdd = super().addContentToBookDocument_case_p(content)

        elif case == "i":  # image generated
            toAdd = (
                '<p> </p><p id="balise_'
                + str(self.imageAddedCnt)
                + '"><img loading="lazy" class="lazyload articleImageSquare_CGEN" height="400" width="400" src="https://cdn.shopify.com/s/files/1/0254/1564/7309/files/Iphone-spinner-1.gif" data-src="'
                + content
                + '" alt="'
                + self.chaptersList[self.imageAddedCnt]
                + '" /></p>'
            )
            self.imageAddedCnt += 1

        elif case == "c":  # collection image
            altTxt = createAltTxtFromImageName(content)
            linkCollection = "/collections/" + getCollectionSlugFromName(content)
            toAdd = (
                '<p id="balise_'
                + str(self.imageAddedCnt)
                + '"> </p><p> </p><div class="collectionFeatured_container"><img loading="lazy" height="400" width="400" class="lazyload collectionFeatured_img" src="https://cdn.shopify.com/s/files/1/0254/1564/7309/files/Iphone-spinner-1.gif" data-src="'
                + content
                + '" alt="collection '
                + altTxt
                + '" /> <button onclick="location.href=\''
                + linkCollection
                + '\'" class="btn global-button global-button--primary cgenCustom-buttonOrange collectionFeatured_btn">Découvrir</button></div>'
            )

            self.imageAddedCnt += 1

        elif case == "2":
            if content.startswith("x "):
                content = content[2:]
            toAdd = "<h2>" + content + "</h2>"

        self.body_html += toAdd

    def createVignetteUrl(self, pathToVignette):
        for filename in os.listdir(pathToVignette):
            file_path = os.path.join(pathToVignette, filename)
            if os.path.isfile(file_path):
                absolute_path = os.path.abspath(file_path)
                self.vignetteUrl = addImageAsAsset_and_getPublicURL(
                    self.title, absolute_path, True
                )
                shutil.rmtree(pathToVignette)

    def createAndPublishImageVignette(self):

        # TODO : checker si produits a plus de 200 images déjà attachées

        image = shopify.Image()
        image.product_id = 8700819341647  # idProduitImagesHolder
        image.src = self.vignetteUrl
        image.alt = self.title
        image.save()
        return image

    def findBestTags(self):
        global tags
        bestTags = openAI_text.makeAnApiCall_findBestTags(
            self.contentForBestTagsFinding, tags
        )
        bestTags = bestTags[0].split(", ")
        bestTags = list(set(bestTags).intersection(tags))
        if len(bestTags) == 0:
            bestTags.append("Divers")
        if len(bestTags) > 2:
            bestTags = bestTags[:2]

        tagsString = ",".join(bestTags)
        return tagsString

    def publish(self):

        self.createFeaturedProductsSection()
        self.createOutboundLinksSection()

        article = shopify.Article()
        article.title = self.title
        article.body_html = self.body_html

        article.blog_id = BLOG_ID
        article.author = "Cyril Gendarme"
        article.published = "true"
        article.handle = self.urlSlug
        tags = self.findBestTags()
        article.attributes["tags"] = tags

        metaDesc = getMax120FirstSentences(self.body_html)
        article.metafields_global_description_tag = metaDesc

        article.save()

        image = self.createAndPublishImageVignette()

        article.image = image
        article.save()

    def getFeaturedProdSectionMainHtml(self, prodId):
        query = (
            """{
                product(id: "gid://shopify/Product/"""
            + prodId
            + """") {
                    title
                    onlineStoreUrl
                    media(first: 1) {
                    edges {
                        node {
                            ... on MediaImage {
                        image {
                            originalSrc
                        }
                        }
                        }
                    }
                    }
                }
                }"""
        )

        result = shopify.GraphQL().execute(query)
        result_jsonObject = json.loads(result)
        title = result_jsonObject["data"]["product"]["title"]
        url = result_jsonObject["data"]["product"]["onlineStoreUrl"]
        imageUrl = result_jsonObject["data"]["product"]["media"]["edges"][0]["node"][
            "image"
        ]["originalSrc"]
        toAdd = '<section class="custom-grid article-prod"><div class="one-half article-prod_left-column"><img class="lazyload" src="https://cdn.shopify.com/s/files/1/0254/1564/7309/files/Iphone-spinner-1.gif" data-src="{}" alt="{}"></div><div class="one-half article-prod_right-column"><p>{}</p><a class="btn global-button global-button--primary cgenCustom-buttonOrange" href="{}">{}</a></div></section>'.format(
            imageUrl, title, title, url, show_more_dict[changeSomeExtension(self.lang)]
        )
        return toAdd

    def createFeaturedProductsSection(self):
        idList = super().createFeaturedProductsSection()

        if idList == None:
            return

        toAdd = (
            '<p id="balise_'
            + str(self.lastBaliseNum)
            + '"> </p><p> </p><h2>Porte-bonheur présenté dans cet article :</h2>'
        )

        for prodId in idList:
            prodId = removeLastCharCR(prodId)

            if prodId != None:
                toAdd += self.getFeaturedProdSectionMainHtml(prodId)

        self.body_html += toAdd

    # def postImageAndRetrieveUrl(self, imageName, imagePath):
    #     image_url_pulished = addImageAsAsset_and_getPublicURL(
    #         imageName, imagePath, True
    #     )
