import os
import sys

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)
import threading
import urllib.request

import mains.mains_vars as mains_vars
import sites_config.actual_config as actual_config
from content_creation.openAI.openAI_image import *
from content_creation.openAI.openAI_text import *
from content_creation.topic import *
from helpers.debugging import *
from helpers.files_mgmt import *


# To manage efficient currency on the different tasks, we'll work with threads


def thread_image(topic, chapter, topicName, imageCnt, topicCnt):
    chapter = remove_newline_beginCharacters(chapter)

    # Create image name
    imageName = replaceAllShittyCharacters(chapter)
    imageName = imageName.replace("_", " ")
    imageName = topicName + " - " + imageName
    imagePath_png = os.path.join(
        actual_config.mainPath, str(topicCnt), "contentImages", imageName + ".png"
    )
    imagePath_jpg = os.path.join(
        actual_config.mainPath, str(topicCnt), "contentImages", imageName + ".jpg"
    )

    # Check if image already exists. If not, create it through API call
    if not os.path.exists(imagePath_jpg):
        imageUrl = makeAnApiCall_Image(topic, topicName + " - " + chapter, imageCnt)
        urllib.request.urlretrieve(imageUrl, imagePath_png)
        # Convert the image from .png ot .jpg
        with Image.open(imagePath_png) as img:
            # Convert the image to RGB mode
            rgb_img = img.convert("RGB")
            # Save the image as .jpg
            rgb_img.save(imagePath_jpg, "JPEG")
            # Remove the original .png file
            os.remove(imagePath_png)

    topic.imageNamesList.append(imageName)
    topic.imagePathsList.append(imagePath_jpg)
    topic.imagePosList.append(imageCnt)
    topic.nbOfImageThreadRunning -= 1


# Launch a chapter (title + content)
def thread_function_createParagraphs(paragraph, h2, valNodeCnt, aTopic):
    aTopic.launchTextNode(h2, "2", valNodeCnt)
    valNodeCnt += 1
    aTopic.launchTextNode(paragraph + "\n", "p", valNodeCnt)


# Launch a title or a paragraph content
def thread_function_createOneTextualContent(content, case, valNodeCnt, aTopic):
    aTopic.launchTextNode(content, case, valNodeCnt)


def thread_tasks_whole_post_content(aTopic, topicTitle, chapters, topicCnt):

    wordDocPath = os.path.join(actual_config.mainPath, topicTitle + ".docx")
    paragraph_list = []
    h2_list = []

    # Has to create base content if the .docx file doesn't exist yet
    if not os.path.exists(wordDocPath):

        testPassed = False
        while not testPassed:

            prompt = replaceBeaconsInString(
                openAI_config.fullContentPrompt,
                [topicTitle, str(len(chapters)), "".join(chapters)],
            )

            content = makeAnApiCall(prompt, True, True, 16000, True)
            content = remove_newline_beginCharacters(content)
            content = removeHtmlFormatting_inlineOnly(content)
            content = makeAllTitleH2(content)
            h2_list = re.findall(r"<h2>(.*?)</h2>", content, flags=re.DOTALL)
            paragraph_list = re.findall(
                r"<h2>.*?</h2>\s*(.*?)(?=<h2>|$)", content, flags=re.DOTALL
            )

            # Done to avoid bugs where AI send shitty content
            if len(h2_list) == len(chapters):

                new_paragraph_list = []

                for i, paragraph in enumerate(paragraph_list):
                    # If Q/A condition + second to last (=Q/A)  ->   special call to create Q/A section
                    paragraph = makeAnApiCall_forContentOptimization(
                        paragraph, True if i == len(paragraph_list) - 2 else False
                    )
                    paragraph = makeSureThatLastCharIsPunc(paragraph)
                    paragraph = removeHtmlFormatting(paragraph)
                    paragraph = removeFirstCharBlanc_and_ListFormatting(paragraph)
                    new_paragraph_list.append(paragraph.split("\n"))

                doc = generateTempWord(
                    h2_list, new_paragraph_list, topicTitle, aTopic, wordDocPath
                )

                # If not scheduled, allow for real time correction before continuing (making thje generation a little less costly)
                if not actual_config.isScheduled:
                    input(
                        "generate_allPostContent is ready for  :  "
                        + topicTitle
                        + "\nPress any key to continue"
                    )
                # Code made to concatenate text paragraphs related to a subtitle as a common bloc
                doc = Document(wordDocPath)
                concatenate_paragraph = ""
                is_intro = True
                for paragraph in doc.paragraphs[1:]:
                    if "Heading" in paragraph.style.name:
                        h2_list.append(paragraph.text)
                        if is_intro:
                            is_intro = False
                        else:
                            paragraph_list.append(concatenate_paragraph)
                        concatenate_paragraph = ""
                    else:
                        concatenate_paragraph += paragraph.text + "\n"
                paragraph_list.append(concatenate_paragraph)

                testPassed = True

            else:
                log_error(
                    " AI sent shitty all post content $$$$$$$$$$$$$  "
                    + str(len(h2_list))
                    + "  "
                    + str(len(chapters)),
                    4,
                    0,
                )
                log_error(content, 0, 0)

    # If the base content .docx file already exists, load it
    else:
        # Code made to concatenate text paragraphs related to a subtitle as a common bloc
        doc = Document(wordDocPath)
        concatenate_paragraph = ""
        # is_intro = True
        for paragraph in doc.paragraphs[1:]:
            if "Heading" in paragraph.style.name:
                h2_list.append(paragraph.text)
                # if is_intro:
                #     is_intro = False
                # else:
                paragraph_list.append(concatenate_paragraph)
                concatenate_paragraph = ""
            else:
                concatenate_paragraph += paragraph.text + "\n"
        paragraph_list.append(concatenate_paragraph)

    # Create multilingue content
    if not is_step_achieved(
        os.path.join(actual_config.mainPath, str(topicCnt), "scheduled_steps"),
        2,  # step 2 = main content generation
    ):
        return

    # Delegate the translation task to a Topic obj, the work being executed in a thread

    nodeCnt = 1  # start at 1 because Title
    for paragraph in paragraph_list:
        paragraph = removeHtmlFormatting(paragraph)
        thread = threading.Thread(
            target=thread_function_createOneTextualContent,
            args=(paragraph, "p", nodeCnt, aTopic),
            name="thread_function_createOneTextualContent - paragraph",
        )
        mains_vars.contentThreads.append(thread)
        thread.start()
        nodeCnt += 2
        time.sleep(0.2)

    nodeCnt = 2  # start at 2 because Title + intro
    for h2 in h2_list:
        h2 = removeHtmlFormatting(h2)
        thread = threading.Thread(
            target=thread_function_createOneTextualContent,
            args=(h2, "2", nodeCnt, aTopic),
            name="thread_function_createOneTextualContent - paragraph",
        )
        mains_vars.contentThreads.append(thread)
        thread.start()
        nodeCnt += 2
        time.sleep(0.2)


def thread_intro(aTopic, _topic, topicTitle):
    wordDocPath = actual_config.mainPath + _topic + ".docx"

    # if docx already exists, use it (case of a multilingue website, original lang post already generated)
    if os.path.exists(wordDocPath):
        doc = Document(wordDocPath)
        temp_paragraphs = [p.text for p in doc.paragraphs[1:]]
        intro = temp_paragraphs[0]

    else:
        prompt = replaceBeaconsInString(
            openAI_config.introPrompt,
            topicTitle + " - " + _topic,
            openAI_config.introSize,
        )
        condition = ""
        while condition != "a":
            intro = makeAnApiCall(prompt, True, False, 120)
            intro = remove_newline_beginCharacters(intro)
            intro = makeSureThatLastCharIsPunc(intro)
            if debugging:
                condition = "a"
            else:
                condition = input("Press 'a' if ok : ")

    aTopic.setIntro(intro)
    aTopic.launchTextNode(intro, "p-i", 1)
    aTopic.launchTextNode(openAI_config.tableOfContent, "p", 2)


def doTasks():

    # global listOfLocalThreads
    # listOfLocalThreads=[]

    cnt = 0

    for _topic in mains_vars.topics:

        topic = mains_vars.topic_list[cnt]
        _topic = remove_newline_beginCharacters(_topic)
        cnt += 1
        imageCnt = 1

        # generate title
        if mains_vars.title_list[cnt - 1] != "":
            title = mains_vars.title_list[cnt - 1]
            # topic.add_title() means launching content generation for the final .docx
            if is_step_achieved(
                os.path.join(actual_config.mainPath, str(cnt), "scheduled_steps"),
                2,  # step 2 = main content generation
            ):
                topic.add_title(title)
        else:
            mains_vars.title_list[cnt - 1] = title = generate_title(topic, _topic)

        # generate chapters list + continue if no chapters
        chaptersList = []
        mains_vars.chaptersStaticFile = os.path.join(
            actual_config.mainPath, str(cnt), "chapters.txt"
        )

        if mains_vars.hasStaticChapters == True or actual_config.isScheduled == True:
            if mains_vars.hasToUseTemplate == False:
                chaptersList = readlLines_inTxtFile(mains_vars.chaptersStaticFile)
                if len(chaptersList) == 0:
                    # Gotta generate chapters
                    prompt = (
                        "Find 20 chapters ideas for a blog post titled: "
                        + _topic
                        + ". Each subtitle must cover a specific topic that is semantically different from the others. The subtitles must be short (max 40 characters each). Don't give explanation, just a list of raw subtitles."
                    )
                    putContent_inTxtFile(
                        mains_vars.chaptersStaticFile,
                        makeAnApiCall(prompt, True, isForLinkTitle=False),
                    )

                chaptersList.append(
                    "\n" + QA_dict[changeSomeExtension(mains_vars.promptLang)]
                )
                chaptersList.append(
                    "\n" + Conclusion_dict[changeSomeExtension(mains_vars.promptLang)]
                )

            else:
                chaptersList = readlLines_inTemplateFile_thenReplaceBeacon(_topic)
                if len(chaptersList) == 0:
                    # Gotta generate chapters
                    prompt = (
                        "Find 20 chapters ideas for a blog post titled: "
                        + _topic
                        + ". Each subtitle must cover a specific topic that is semantically different from the others. The subtitles must be short (max 40 characters each)."
                    )
                    putContent_inTxtFile(
                        mains_vars.chaptersStaticFile,
                        makeAnApiCall(prompt, True, isForLinkTitle=False),
                    )

        mains_vars.chaptersList_list.append(chaptersList)

        if not is_step_achieved(
            os.path.join(actual_config.mainPath, str(cnt), "scheduled_steps"),
            1,  # step 1 = chapters
        ):
            continue

        # Generate intro, if not already done (savec in base .docx file)
        if not is_step_achieved(
            os.path.join(actual_config.mainPath, str(cnt), "scheduled_steps"),
            2,  # step 2 = main content generation
        ):
            thread = threading.Thread(
                target=thread_intro,
                args=(topic, _topic, title),
                name="thread_intro (createContent)",
            )
            mains_vars.contentThreads.append(thread)
            thread.start()

        # We launch main (=english) text, then we launch translations
        thread = Thread(
            target=thread_tasks_whole_post_content,
            args=(topic, _topic, chaptersList, cnt),
        )
        # imageCnt += 1
        thread.name = _topic
        # listOfLocalThreads.append(thread)
        mains_vars.contentThreads.append(thread)
        thread.start()
        time.sleep(0.1)

        # We launch images and main content text generation
        if mains_vars.hasImages == True:
            for chapter in chaptersList:
                thread = Thread(
                    target=thread_image, args=(topic, chapter, _topic, imageCnt, cnt)
                )
                imageCnt += 1
                thread.name = chapter
                mains_vars.contentThreads.append(thread)
                thread.start()
                time.sleep(0.2)
        # imageCnt += 1

    # some time to be sure that all quick jobs needed before launching API call threads are achieved before waiting for them to be finished
    time.sleep(10)

    # Waiting for all threads and jobs to be finished
    for thread in mains_vars.contentThreads:
        thread.join()

    log_error("All conthent threads finished", 3, 0)

    cnt = 0
    for _topic in mains_vars.topics:
        topic = mains_vars.topic_list[cnt]
        cnt += 1

        cntLang = 0
        for lang in wordpress_mgmt.langs:
            while not (topic.linked_list_ListLangs[cntLang].allShitDone):
                topic.linked_list_ListLangs[cntLang].removeAllRemovableNodes()
                time.sleep(0.2)
            cntLang += 1

        log_error(
            "!!!!!!!! "
            + _topic
            + " finished !!!!!!!!!!!!   (threading. active_count()  = "
            + str(threading.active_count())
            + ")"
        )


def doTasks_livreTrad(topic):

    doc = mains_vars.bookDoc

    nodeCnt = 0

    afterTitle = False
    afterTableOfContent = False

    chapterContent = ""

    for paragraph in doc.paragraphs:

        if not (paragraph.text == "" or paragraph.text == " "):

            if (
                "Table des matières" in paragraph.text
                or "table des matières" in paragraph.text
                or "TABLE DES MATI" in paragraph.text
            ):
                afterTableOfContent = True
                chapterContent = ""

            if paragraph.style.name != "Normal" and chapterContent != "" and afterTitle:
                chapterContent = chapterContent[:-1]

                if not is_only_whitespace(chapterContent):
                    debugCntTradTasks()
                    topic.launchTextNode(chapterContent, "p", nodeCnt)
                    nodeCnt += 1

                chapterContent = ""

            if "Heading 1" in paragraph.style.name:
                if afterTitle:
                    topic.launchTextNode(paragraph.text, "1", nodeCnt)
                    debugCntTradTasks()
                    nodeCnt += 1

            elif "Heading 2" in paragraph.style.name:
                if afterTableOfContent:
                    afterTitle = True
                topic.launchTextNode(paragraph.text, "2", nodeCnt)
                debugCntTradTasks()
                nodeCnt += 1

            elif "Heading 3" in paragraph.style.name:
                if afterTableOfContent:
                    afterTitle = True
                topic.launchTextNode(paragraph.text, "3", nodeCnt)
                debugCntTradTasks()
                nodeCnt += 1

            elif "Heading 4" in paragraph.style.name:
                if afterTableOfContent:
                    afterTitle = True
                topic.launchTextNode(paragraph.text, "4", nodeCnt)
                debugCntTradTasks()
                nodeCnt += 1

            elif paragraph.style.name == "Normal" or "List" in paragraph.style.name:
                if afterTableOfContent:
                    afterTitle = True
                chapterContent += paragraph.text + "\n\n"

            elif (
                paragraph.style.name == "Table of Contents"
                or "Table des matières" in paragraph.text
            ):
                if afterTableOfContent:
                    afterTitle = True
            else:
                if afterTableOfContent:
                    afterTitle = True
                chapterContent += paragraph.text + "\n\n"

    if chapterContent != "":
        chapterContent = chapterContent[:-1]

        if not is_only_whitespace(chapterContent):
            topic.launchTextNode(chapterContent, "p", nodeCnt)
            nodeCnt += 1
        chapterContent = ""

    # Waiting for all threads and jobs to be finished
    for thread in mains_vars.contentThreads:
        thread.join()

    cntLang = 0
    for lang in wordpress_mgmt.langs:
        while not (topic.linked_list_ListLangs[cntLang].allShitDone):
            time.sleep(0.2)
            topic.linked_list_ListLangs[cntLang].removeAllRemovableNodes()
        cntLang += 1

    log_error(
        "!!!!!!!!  finished !!!!!!!!!!!!   (threading. active_count()  = "
        + str(threading.active_count())
        + ")"
    )
