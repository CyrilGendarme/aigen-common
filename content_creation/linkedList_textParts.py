import os
import sys

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)

from docx import Document

import content_creation.openAI.openAI_config as prompt_vars
import content_creation.word_translation_formatting as word_translation_formatting
import mains.mains_vars as mains_vars
import sites_config.actual_config as actual_config
from content_creation.openAI.openAI_text import *
from helpers.files_mgmt import *
from helpers.langs_dictionnaries import *
from helpers.strings_magnifier import *

######################################################################
# Here is a linked list allowing asynchronous translation in threads,
# while keeping good order for the final result ######################
######################################################################


class Node:
    def __init__(self, val, string, belongingList, case, next=None):
        self.val = val
        self.string = string
        self.next = next
        self.correctionDone = False
        self.imageGenDone = False
        self.case = case
        self.belongingList = belongingList


class LinkedList:
    def __init__(self, cnt, lang, _topic):

        self.doc = Document()
        self.head = None

        if mains_vars.bookDoc != None:
            pathTrad = os.path.join(actual_config.mainPath, getLangLonger(lang))
            if not os.path.exists(pathTrad):
                os.makedirs(pathTrad)
            self.wordDocPath = os.path.join(pathTrad, "trad.docx")
        else:
            self.wordDocPath = os.path.join(
                actual_config.mainPath, str(cnt), getLangLonger(lang) + ".docx"
            )

        self.allShitDone = False
        self.everythingIsFinished = False
        self.lang = lang
        self.topic = _topic

        self.translationsAlreadyDone = True
        if not os.path.exists(self.wordDocPath):
            self.translationsAlreadyDone = False
            custom_log("Creating " + self.wordDocPath, 3)
            
        # Gotta split the check, because if word doesn't exist, throw PackageNotFoundError
        elif (
            len(
                " ".join(
                    [
                        paragraph.text
                        for paragraph in Document(self.wordDocPath).paragraphs
                    ]
                )
            )
            == 0
        ):
            self.translationsAlreadyDone = False
            custom_log("Not enough content in " + self.wordDocPath, 3)

    def getTranslationsAlreadyDone(self):
        return self.translationsAlreadyDone

    def getTranslatedTopic(self):
        if self.lang != mains_vars.promptLang:
            return makeAnApiCall_Traduction_simple(self.topic, self.lang)
        else:
            return self.topic

    def length(self):
        node = self.head
        count = 0
        while node:
            count += 1
            node = node.next
        return count

    def addNode(self, new_node):
        self.allShitDone = False
        new_node.next = self.head
        self.head = new_node

    def remove(self, node_to_remove):
        node = self.head
        prev = None
        while node and node.val != node_to_remove.val:
            prev = node
            node = node.next
        if node is None:
            return
        if prev is None:
            self.head = node.next
            node.belongingList = None
            return node.string
        else:
            prev.next = node.next
            node.belongingList = None
            return node.string

    def contains(self, node_to_find):
        node = self.head
        while node:
            if node == node_to_find:
                return True
            node = node.next
        return False

    def isNextInList_and_IsDone(self, nodeToCompare):
        node = self.head
        result = nodeToCompare

        if not self.contains(nodeToCompare):
            return False

        while node:
            if node.val <= result.val:
                result = node
            node = node.next

        if nodeToCompare == result and result.correctionDone:
            return True
        else:
            return False

    def get_nextNodeToRemove(self):
        nodeToRemove = self.head
        nodeToCompare = self.head
        size = range(self.length())
        for i in size:
            if nodeToRemove.val > nodeToCompare.val:
                nodeToRemove = nodeToCompare
            if nodeToCompare.next is not None:
                nodeToCompare = nodeToCompare.next
        return nodeToRemove

    def get_node_at_position(self, position):
        node = self.head
        count = 1
        if position < 1:
            return None
        while node and count <= position:
            if count == position:
                return node
            node = node.next
            count += 1
        return None

    def closeDoc(self):
        # Only save if content is required, otherwise it would erase the .docx file with empty content
        if not self.translationsAlreadyDone:
            custom_capitalize_docx(self.wordDocPath)
            self.doc.save(self.wordDocPath)
            if mains_vars.bookDoc != None:
                word_translation_formatting.do_tasks(self.lang, self.wordDocPath)

    def removeAllRemovableNodes(self):
        listSize = self.length()
        if listSize == 0:
            self.closeDoc()
            self.allShitDone = True
        while listSize > 0:
            # Retrieve the node with the lowest val
            chosenVal = 99999
            chosenPos = 99999
            cnt = 0
            while cnt <= listSize:
                node = self.get_node_at_position(cnt)
                if node is not None:
                    aVal = node.val
                    if aVal < chosenVal:
                        chosenVal = aVal
                        chosenPos = cnt
                cnt += 1

            nodeToRemove = self.get_node_at_position(chosenPos)

            if nodeToRemove.case == "p":
                nodeToRemove.string = removeBlankBefore(nodeToRemove.string)
                if nodeToRemove.string == prompt_vars.tableOfContent:
                    nodeToRemove.string = "\n" + nodeToRemove.string
                    self.doc.add_paragraph(nodeToRemove.string)
                else:
                    lines = re.split(r"\n{1,3}", nodeToRemove.string)
                    for line in lines:
                        if line != " " and line != "  " and line != "   ":
                            if line.startswith("- "):
                                # self.doc.add_paragraph(line[2:],  style='List Bullet')
                                self.doc.add_paragraph(line[2:])
                            else:
                                line = removeBlankBefore(line)
                                try:
                                    self.doc.add_paragraph(line)
                                except:
                                    custom_log(
                                        "Error while adding paragraph for lang : "
                                        + self.lang,
                                        4,
                                    )

            elif nodeToRemove.case == "1":
                if mains_vars.bookDoc != None:  # case of livreTrad
                    self.doc.add_page_break()
                self.doc.add_heading(nodeToRemove.string, 1)
            elif nodeToRemove.case == "2":
                nodeToRemove.string = removeLastCharCR(nodeToRemove.string)
                if nodeToRemove.string.startswith("x "):
                    nodeToRemove.string = nodeToRemove.string[2:]
                self.doc.add_heading(nodeToRemove.string, 2)
            elif nodeToRemove.case == "3":
                nodeToRemove.string = removeLastCharCR(nodeToRemove.string)
                if nodeToRemove.string.startswith("x "):
                    nodeToRemove.string = nodeToRemove.string[2:]
                self.doc.add_heading(nodeToRemove.string, 3)
            elif nodeToRemove.case == "4":
                nodeToRemove.string = removeLastCharCR(nodeToRemove.string)
                if nodeToRemove.string.startswith("x "):
                    nodeToRemove.string = nodeToRemove.string[2:]
                self.doc.add_heading(nodeToRemove.string, 4)
            self.remove(nodeToRemove)

            listSize = self.length()

            if listSize == 0:
                self.closeDoc()
                self.allShitDone = True
