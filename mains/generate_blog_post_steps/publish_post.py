import os
import sys

from helpers.files_mgmt import (
    are_all_steps_achieved,
    create_file_if_inexistant,
    is_step_achieved,
)

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)
import subprocess
import time

from docx import Document

import content_publishing.shopify_mgmt as shopify_mgmt
import content_publishing.wordpress_mgmt as wordpress_mgmt
import mains.mains_vars as mains_vars
import sites_config.actual_config as actual_config
import ui as ui
from helpers.debugging import *
from helpers.langs_dictionnaries import *
from helpers.strings_magnifier import *

bookDocument = {}
bookChapterList = {}


def add_table_of_contents(doc, chapterList):  # TODO --> It's buggy for now
    toc_paragraph = doc.add_paragraph("Table of Contents", style="Heading1")
    for title in chapterList:
        toc_paragraph.add_run().add_field('TOC \\h \\z \\t "%s"' % title)


def closeDocument():
    if mains_vars.hasToUseTemplate == True:
        for lang in wordpress_mgmt.langs:
            doc = bookDocument[lang]
            # add_table_of_contents(doc, bookChapterList[lang])
            doc.save(os.path.join(actual_config.mainPath, "book_" + lang + ".docx"))


def doTasks():

    collectionImgsSelected = False

    if mains_vars.hasToUseTemplate == True:
        for lang in wordpress_mgmt.langs:
            bookDocument[lang] = Document()
            bookChapterList[lang] = []

    # if (actual_config.site != "LPDB"):
    #     wordpressMgmt.initWpMgmt()

    cnt = 0
    for _topic in mains_vars.topics:

        cnt += 1

        myStepsDir = os.path.join(actual_config.mainPath, str(cnt), "scheduled_steps")

        # A content creation step is not acheieved, or the 7_publishing step token is present -> continue
        if actual_config.isScheduled and not are_all_steps_achieved(myStepsDir):
            print("won't do for : " + _topic)
            continue
        print("will do for : " + _topic)

        upperLevelTopic = mains_vars.topic_list[cnt - 1]
        categoryId = upperLevelTopic.getCategoryId()

        wordpress_mgmt.vignetteHasBeenDone = False

        # Post the images and store the urls
        img_urls = []
        imgs_name_and_path = upperLevelTopic.generateListOfImagesForPublishing()
        for img_data in imgs_name_and_path:
            if actual_config.site == "LPDB":
                # TODO
                pass
            else:
                img_urls.append(
                    wordpress_mgmt.cgenWp_publishImageAndGetUrlSlug(
                        img_data[0], img_data[1], True
                    )
                )
            time.sleep(0.2)

        cntLang = 0
        for lang in wordpress_mgmt.langs:

            chaptersList_withTranslations = []

            topic = upperLevelTopic.linked_list_ListLangs[cntLang]
            chaptersList = mains_vars.chaptersList_list[cnt - 1]

            if actual_config.site == "LPDB":
                article = shopify_mgmt.articleMgmt()
            else:
                article = wordpress_mgmt.articleMgmt()

            article.setLang(lang)
            article.createUrlSlug(topic.getTranslatedTopic())

            article.setContentForBestTagsFinding(upperLevelTopic.getIntro())
            article.setDirectoryCnt(cnt)

            if actual_config.site != "LPDB":
                article.initProdImgsList()

            doc = Document(
                os.path.join(
                    actual_config.mainPath, str(cnt), getLangLonger(lang) + ".docx"
                )
            )

            if (
                mains_vars.hasImages == True
                and mains_vars.hasCollectionImages == True
                and actual_config.site == "LPDB"
                and not (mains_vars.hasToUseTemplate == True and collectionImgsSelected)
                and not actual_config.isScheduled
            ):
                mains_vars.listOfSelectedCollections = []
                ui.createComboBox_numSelect(
                    len(chaptersList), mains_vars.title_list[cnt - 1]
                )
                for chapterNum in mains_vars.listOfSelectedChapters:
                    ui.createComboBox_chapterSelect()
                    collectionImgsSelected = True

            h2Cnt = 0

            for paragraph in doc.paragraphs:
                if paragraph.style.name == "Heading 1":
                    paragraph.text = removeLastCharIfPeriod(paragraph.text)
                    if mains_vars.hasToUseTemplate == True:
                        bookDocument[lang].add_page_break()
                        # bookDocument[lang].add_heading(paragraph.text, 1)
                        bookDocument[lang].add_heading(_topic, 1)
                    article.setTitle(paragraph.text)
                elif paragraph.style.name == "Heading 2":
                    paragraph.text = removeLastCharIfPeriod(paragraph.text)
                    chaptersList_withTranslations.append(paragraph.text)

            if actual_config.site == "LPDB":

                custom_log("!!!!!! LPDB vignette system to be reworked", 4)
                sys.exit(1)

                # createVignetteImage(
                #     actual_config.mainPath + str(cnt + 1) + "\\mainImage", _topic
                # )
                # article.createVignetteUrl(
                #     actual_config.mainPath + str(cnt + 1) + "\\VignetteResult"
                # )
            else:
                article.createVignetteUrl(
                    os.path.join(actual_config.mainPath, str(cnt), "mainImage")
                )

            article.setChaptersList(chaptersList_withTranslations)
            if mains_vars.hasToUseTemplate == True:
                article.setBookDocument(bookDocument[lang])

            for paragraph in doc.paragraphs:
                if paragraph.style.name == "Heading 1":
                    pass
                elif paragraph.style.name == "Heading 2":
                    if mains_vars.hasImages == True:
                        if h2Cnt in mains_vars.listOfSelectedChapters:
                            if actual_config.site == "LPDB":
                                tempSlug = mains_vars.listOfSelectedCollections.pop()
                                imageUrl = (
                                    "https://cdn.shopify.com/s/files/1/0254/1564/7309/t/7/assets/"
                                    + tempSlug
                                )
                                mains_vars.listOfSelectedCollections.insert(0, tempSlug)
                            # else :
                            #     TODO
                            article.addContentToHTML(imageUrl, "c")
                        else:
                            article.addContentToHTML(img_urls[h2Cnt], "i")

                    paragraph.text = removeLastCharIfPeriod(paragraph.text)
                    article.addContentToHTML(paragraph.text, "2")

                    h2Cnt += 1
                else:
                    paragraph.text = sublimeParagraph(paragraph.text)
                    article.addContentToHTML(paragraph.text, "p")

            article.setCategorieId(categoryId)
            article.publish()
            time.sleep(0.5)

            cntLang += 1

        # We are creating two new step tokens : check if publication has been done correclty before removing content
        if actual_config.isScheduled:
            create_file_if_inexistant(
                os.path.join(
                    actual_config.mainPath,
                    str(cnt),
                    "scheduled_steps",
                    "7_published__to_remove_if_republishing_needed",
                )
            )

    if mains_vars.hasToUseTemplate == True:
        for lang in wordpress_mgmt.langs:
            doc = bookDocument[lang]
            # add_table_of_contents(doc, bookChapterList[lang])
            doc.save(os.path.join(actual_config.mainPath, "book_" + lang + ".docx"))


# def doTasks_livreTrad(topic):

#     if (mains_vars.hasToUseTemplate == True):
#         for lang in wordpress_mgmt.langs:
#             bookDocument[lang] = Document()
#             bookChapterList[lang] = []


#     cnt = 0
#     # for _topic in mains_vars.topics:

#     # _topic = topic.get

#     # upperLevelTopic=mains_vars.topic_list[cnt]

#     upperLevelTopic = topic
#     categoryId = upperLevelTopic.getCategoryId()

#     # wordpressMgmt.vignetteHasBeenDone=False

#     cntLang=0
#     for lang in wordpress_mgmt.langs:

#         chaptersList_withTranslations=[]

#         topic = upperLevelTopic.linked_list_ListLangs[cntLang]
#         # chaptersList = mains_vars.chaptersList_list[cnt]

#         # if (actual_config.site == "LPDB"):
#         #     article = shopifyMgmt.articleMgmt()
#         # else :
#         #     article = wordpressMgmt.articleMgmt()

#         # article.setLang(lang)
#         # article.createUrlSlug(topic.getTopic())


#         # article.setContentForBestTagsFinding(upperLevelTopic.getIntro())
#         # article.setDirectoryCnt(cnt+1)


#         # print(actual_config.mainPath + str(cnt+1) + "\\" + lang + ".docx")
#         doc = Document(actual_config.livresPath + lang + ".docx")


#         # if mains_vars.hasImages == True and mains_vars.hasCollectionImages == True and actual_config.site == "LPDB" and not (mains_vars.hasToUseTemplate == True and collectionImgsSelected) :
#         #     mains_vars.listOfSelectedCollections=[]
#         #     ui.createComboBox_numSelect(len(chaptersList), mains_vars.title_list[cnt])
#         #     for chapterNum in  mains_vars.listOfSelectedChapters:
#         #         ui.createComboBox_chapterSelect()
#         #         collectionImgsSelected = True


#         h2Cnt=0

#         for paragraph in doc.paragraphs:
#             if paragraph.style.name=='Heading 1':
#                 paragraph.text = removeLastCharIfPeriod(paragraph.text)
#                 if (mains_vars.hasToUseTemplate == True):
#                     bookDocument[lang].add_page_break()
#                     # bookDocument[lang].add_heading(paragraph.text, 1)
#                     bookDocument[lang].add_heading(_topic, 1)
#                 # article.setTitle(paragraph.text)
#             elif paragraph.style.name=='Heading 2':
#                 paragraph.text = removeLastCharIfPeriod(paragraph.text)
#                 chaptersList_withTranslations.append(paragraph.text)


#         # if (actual_config.site == "LPDB"):
#         #     createVignetteImage(actual_config.mainPath + str(cnt+1) + "\\mainImage", _topic)
#         #     article.createVignetteUrl(actual_config.mainPath + str(cnt+1) + "\\VignetteResult")
#         # else :
#         #     article.createVignetteUrl(actual_config.mainPath + str(cnt+1) + "\\mainImage")


#         article.setChaptersList(chaptersList_withTranslations)
#         if (mains_vars.hasToUseTemplate == True):
#             article.setBookDocument(bookDocument[lang])

#         for paragraph in doc.paragraphs:
#             if paragraph.style.name=='Heading 1':
#                 pass
#             elif paragraph.style.name=='Heading 2':
#                 h2Cnt += 1

#                 if mains_vars.hasImages == True :
#                     if (h2Cnt in mains_vars.listOfSelectedChapters):
#                         if (actual_config.site == "LPDB"):
#                             tempSlug = mains_vars.listOfSelectedCollections.pop()
#                             imageUrl = "https://cdn.shopify.com/s/files/1/0254/1564/7309/t/7/assets/" + tempSlug
#                             mains_vars.listOfSelectedCollections.insert(0, tempSlug)
#                         # else :
#                         #     TODO
#                         article.addContentToHTML(imageUrl, 'c')
#                     else :
#                         imageUrl = upperLevelTopic.getImageDataAndRemove_atPos(h2Cnt)
#                         article.addContentToHTML(imageUrl, 'i')

#                 paragraph.text = removeLastCharIfPeriod(paragraph.text)
#                 article.addContentToHTML(paragraph.text, '2')
#             else :
#                 paragraph.text = sublimeParagraph(paragraph.text)
#                 article.addContentToHTML(paragraph.text, 'p')


#         article.setCategorieId(categoryId)
#         article.publish()
#         time.sleep(.5)

#         cntLang += 1

#     cnt += 1


#     if (mains_vars.hasToUseTemplate == True):
#         for lang in wordpress_mgmt.langs:
#             doc = bookDocument[lang]
#             # add_table_of_contents(doc, bookChapterList[lang])
#             doc.save(actual_config.mainPath+'\\book_' + lang + '.docx')
