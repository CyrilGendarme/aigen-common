import sys, os

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)

from docx import Document

import sites_config.actual_config as actual_config
from sites_config.actual_config import *


def readlLines_inTxtFile(path):
    lines = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            if line != "" and line != " " and line != "\n":
                lines.append(line)
    return lines


def readlLines_inTemplateFile_thenReplaceBeacon(topic="TOPIC", regex="$$$"):
    lines2 = []
    path = actual_config.mainPath + "chapters template.txt"
    lines = readlLines_inTxtFile(path)
    for line in lines:
        lines2.append(line.replace(regex, topic))
    return lines2


def generateTempWord(h2_list, paragraph_list, topicTitle, aTopic, wordDocPath):
    doc = Document()

    doc.add_heading(topicTitle, 1)

    doc.add_paragraph(aTopic.intro)

    for h2 in h2_list:
        doc.add_heading(h2, 2)
        paragraph = paragraph_list.pop(0)
        doc.add_paragraph(paragraph)

    doc.save(wordDocPath)

    return doc
