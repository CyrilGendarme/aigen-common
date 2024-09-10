import os
import sys

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)

import base64
from tempfile import NamedTemporaryFile

import requests
from bs4 import BeautifulSoup
from unidecode import unidecode

from content_creation.linkedList_textParts import *
from content_creation.openAI.openAI_text import *
from content_creation.topic import *

# import content_publishing.publish_common as publish_common
from content_publishing.publish_common import *
from helpers.files_mgmt import *
from helpers.strings_magnifier import *

user = ""
password = ""
urls = []
langs = []
imageHolderUrl_base = ""
slugWpApiEndpoint = "/wp-json/wp/v2"
imageHolderUrl = imageHolderUrl_base + slugWpApiEndpoint
baseUrl = ""

wp_connection = ""
credentials = ""
token = ""
headers = ""

vignetteUrl = 100  # here because it's common
vignetteHasBeenDone = False


def initWpMgmt():
    global wp_connection
    global credentials
    global token
    global headers
    wp_connection = user + ":" + password
    credentials = user + ":" + password
    token = base64.b64encode(credentials.encode())
    headers = {"Authorization": "Basic " + token.decode("utf-8")}


# specific to WordPress sites using woocommerce display on the product pages
def get_image_url_from_url(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        image_element = soup.find(class_="woocommerce-product-gallery__image")

        if image_element:
            image_url = image_element.find("img")["src"]
            return image_url
        else:
            return None

    except Exception as e:
        custom_log(f"An error occurred get_image_from_url: {e}", 4)
        return None


def cgen_wp_publishPost(post_title, post_body, categorieId, slugUrl, url):
    global vignetteUrl

    excerpt = getMax120FirstSentences(post_body)

    post = {
        "title": post_title,
        "status": "publish",
        "content": post_body,
        "author": 1,
        "categories": [categorieId],
        "format": "standard",
        "excerpt": excerpt,
        "featured_media": vignetteUrl,
        "slug": slugUrl,
        "meta": {"description": excerpt, "title": post_title},
    }

    wp_request = requests.post(url + "/posts", headers=headers, json=post)

    if wp_request.status_code != 201:
        custom_log(f"Error publishing post - {wp_request.status_code} - {wp_request.text}", 4)
        # TODO : if doesn't work, try to publish again after
        # (may need to save that lang in a special file, the load it event if 7_... step token is there)


def cgen_wp_insertImg(imageCaption, imageURL, isLocalFile=False):

    hasBeenDone = False
    pseudoConvergenve = 1
    while not hasBeenDone:
        try:
            response_data = None

            media_data = {
                "title": imageCaption,
                "alt_text": imageCaption,  # Todo: ask to generate alt text
                "caption": imageCaption,
                "description": imageCaption,
            }

            files = None  # Initialize files variable

            if isLocalFile:
                custom_log(imageURL)
                with open(imageURL, "rb") as file:
                    file_content = file.read()  # Read file content
                    files = {
                        "file": (os.path.basename(imageURL), file_content, "image/jpeg")
                    }

            else:
                raw = requests.get(imageURL).content
                with NamedTemporaryFile(delete=False, mode="wb", suffix=".jpg") as img:
                    img.write(raw)
                    files = {"file": open(img.name, "rb")}

            response = requests.post(
                imageHolderUrl + "/media", headers=headers, data=media_data, files=files
            )
            response_data = response.json()

            imgId = response_data["id"]
            path = extract_path_from_url(response_data["source_url"])

            resp = [imgId, path]

            hasBeenDone = True
            return resp
        except Exception as e:
            pseudoConvergenve += 1
            custom_log(
                f"$$$$$$$$$$$$$$ ERROR UPLAODING IMG TO WORDPRESS...... \n{imageURL}\n{str(e)}"
            )
            if response_data != None:
                custom_log(response_data, 4)
            time.sleep(5)
            if pseudoConvergenve >= 10:
                sys.exit(1)


def cgenWp_publishImageAndGetUrlSlug(imageCaption, imageURL, isLocalFile=False):
    return cgen_wp_insertImg(imageCaption, imageURL, isLocalFile)[1]


def cgenWp_publishImageAndGetId(imageCaption, imageURL, isLocalFile=False):
    return cgen_wp_insertImg(imageCaption, imageURL, isLocalFile)[0]


class articleMgmt(articleMgmt):

    # Used to put products images/links in place of chapter images
    imgProdRatio = 4  # one prod every 4 images
    chapNb = 8
    prodNb = 3
    prods = []
    offsetFirstProd = int(imgProdRatio / 4)
    listOfProdPos = []
    cntImg = 0

    def initProdImgsList(self):
        self.listOfProdPos = []
        self.prods = super().createFeaturedProductsSection()

        if self.prods != None:
            nbOfProdImg = self.chapNb // self.imgProdRatio

            imgPos = self.offsetFirstProd
            for i in range(0, nbOfProdImg):
                self.listOfProdPos.append(imgPos)
                imgPos += self.imgProdRatio

    def addContentToHTML(self, content, case):
        if content == "" or content == None or content == " " or content == "\n":
            return

        if mains_vars.hasToUseTemplate == True:
            super().addContentToBookDocument(content, case)

        toAdd = ""

        if case == "p":
            toAdd = super().addContentToBookDocument_case_p(content)

        elif case == "i":  # image generated
            if self.prods != None and self.cntImg in self.listOfProdPos:
                toAdd = '<br><section id="balise_' + str(self.imageAddedCnt) + '">'
                tempProd = self.prods.pop(0)
                prodContent = self.createFeaturedProductsSection(tempProd)
                if prodContent != None:
                    toAdd += prodContent
                else:
                    toAdd = (
                        '<br><div id="balise_'
                        + str(self.imageAddedCnt)
                        + '" class="articleImageSquare_CGEN--parent"><img decoding="async"  class="articleImageSquare_CGEN" height="400" width="400"  src="'
                        + content
                        + '" alt="'
                        + self.chaptersList[self.imageAddedCnt]
                        + '" /></div>'
                    )
                self.prods.append(tempProd)
                toAdd += "</section>"
            else:
                toAdd = (
                    '<br><div id="balise_'
                    + str(self.imageAddedCnt)
                    + '" class="articleImageSquare_CGEN--parent"><img decoding="async"  class="articleImageSquare_CGEN" height="400" width="400"  src="'
                    + content
                    + '" alt="'
                    + self.chaptersList[self.imageAddedCnt]
                    + '" /></div>'
                )
            self.cntImg += 1

        elif case == "2":
            if content.startswith("x "):
                content = content[2:]
            toAdd = (
                '<h2 id="balise_' + str(self.imageAddedCnt) + '">' + content + "</h2>"
            )
            self.imageAddedCnt += 1  # done here to manage inner page scroll mgmt on Wordpress  #FIXME : what the fuck have I wroten there

        self.body_html += toAdd

    def createVignetteUrl(self, pathToVignette):
        global vignetteUrl
        global vignetteHasBeenDone

        # only do it once, obviously
        if not vignetteHasBeenDone:
            for filename in os.listdir(pathToVignette):
                file_path = os.path.join(pathToVignette, filename)
                if os.path.isfile(file_path):
                    absolute_path = os.path.abspath(file_path)
                    vignetteUrl = cgenWp_publishImageAndGetId(
                        self.title, absolute_path, True
                    )
            vignetteHasBeenDone = True

    def publish(self):
        self.createFeaturedProductsSection()
        self.createOutboundLinksSection()
        cgen_wp_publishPost(
            self.title,
            self.body_html,
            self.categorieId,
            self.urlSlug,
            baseUrl + self.lang + slugWpApiEndpoint,
        )

    def getFeaturedProdSectionMainHtml(self, prodId):
        global wp_connection
        global headers

        if prodId.isdigit():
            api_url = baseUrl + self.lang + "/wp-json/wc/v3/products/" + str(prodId)
        else:
            api_url = baseUrl + self.lang + "/wp-json/wc/v3/products?slug=" + prodId

        try:
            response = requests.get(api_url, headers=headers)

            # Check if the request was successful (status code 200)
            if response.status_code == 200:
                product = response.json()
                if isinstance(product, list) and product:
                    product = product[0]

                title = product["name"]
                url = product["permalink"]
                imageUrl = get_image_url_from_url(url)

                if mains_vars.featuredProductHasOverlay:
                    toAdd = '<div class="article-prod">'

                    toAdd += '<a href="' + url + '">'
                    toAdd += '<div class="cgenCategoryDisplay-imageContainer article-prod_left-column">'
                    toAdd += (
                        '<img decoding="async" class="cgenCategoryDisplay-image lazyloaded" src="'
                        + imageUrl
                        + '"  alt="'
                        + title
                        + '" >'
                    )
                    toAdd += (
                        '<img decoding="async" class="cgenCategoryDisplay-overlay ls-is-cached lazyloaded"  src="'
                        + mains_vars.featuredProductSlug
                        + '"  alt="'
                        + title
                        + ' overlay">'
                    )
                    toAdd += "</div>"
                    toAdd += "</a>"
                    toAdd += (
                        '<div class="one-half article-prod_right-column"><p>'
                        + title
                        + '</p><a class="et_pb_button et_pb_button_0 et_pb_bg_layout_light cgenCustomButton" href="'
                        + url
                        + '">'
                        + show_more_dict[changeSomeExtension(self.lang)]
                        + "</a></div>"
                    )

                    toAdd += "</div>"
                    return toAdd
                else:
                    toAdd = '<a href="{}"><div class="article-prod"><div class="one-half article-prod_left-column"><img class="lazyload" data-src="{}" alt="{}"></div></a><div class="one-half article-prod_right-column"><p>{}</p><a class="et_pb_button et_pb_button_0 et_pb_bg_layout_light cgenCustomButton" href="{}">{}</a></div></div>'.format(
                        url,
                        imageUrl,
                        title,
                        title,
                        url,
                        show_more_dict[changeSomeExtension(self.lang)],
                    )
                    return toAdd
            else:
                custom_log(
                    f"Failed to retrieve products. Status code: {response.status_code}", 4
                )

        except Exception as e:
            custom_log(f"An error occurred in getFeaturedProdSectionMainHtml() : {e}", 4)

    def createFeaturedProductsSection(self, prodId=None):

        idList = super().createFeaturedProductsSection()

        if idList == None:
            return

        # one "replace chapter image with prod"
        if prodId:
            prodId = removeLastCharCR(prodId)
            return self.getFeaturedProdSectionMainHtml(prodId)

        # end section
        else:
            toAdd = (
                '<br><section id="balise_'
                + str(self.lastBaliseNum)
                + '" class="article-prod_mainSection">'
            )
            toAdd += (
                "<h2>" + FeaturedProducts_dict[changeSomeExtension(self.lang)] + "</h2>"
            )

            for prodId in idList:
                prodId = removeLastCharCR(prodId)

                if prodId != None:
                    content = self.getFeaturedProdSectionMainHtml(prodId)
                    if content == None:
                        return
                    toAdd += content

            toAdd += "</section><br>"

        self.body_html += toAdd
