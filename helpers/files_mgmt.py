import os
import sys

from content_creation.openAI import openAI_config
from helpers.debugging import custom_log
from mains import mains_vars

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)

import re
import shutil

from docx import Document

import sites_config.actual_config as actual_config
from sites_config.actual_config import *


def readlLines_inTxtFile(path):
    lines = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if len(line) > 3:  # By pass empty liness
                lines.append(line)
    return lines


def putContent_inTxtFile(path, content):
    with open(path, "w", encoding="utf-8") as file:
        file.write(content)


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
    doc.add_paragraph(openAI_config.tableOfContent)

    for h2 in h2_list:
        doc.add_heading(h2, 2)
        paragraph = paragraph_list.pop(0)
        for paragraph_part in paragraph:
            doc.add_paragraph(paragraph_part)

    doc.save(wordDocPath)

    return doc


def return_docx_as_content_lists(wordDocPath):
    h2_list = []
    paragraph_list = []

    doc = Document(wordDocPath)

    # Code made to concatenate text paragraphs related to a subtitle as a common bloc
    concatenate_paragraph = ""

    for paragraph in doc.paragraphs[1:]:
        # If next paragraph is TOC -> save previous bloc + create new one
        if openAI_config.tableOfContent in paragraph.text:
            paragraph_list.append(concatenate_paragraph)
            concatenate_paragraph = paragraph.text + "\n"

        # If next paragraph is title -> previous bloc saved + title saved
        elif "Heading" in paragraph.style.name:
            paragraph_list.append(concatenate_paragraph)
            concatenate_paragraph = ""
            h2_list.append(paragraph.text)

        # Else, add content to current bloc
        else:
            concatenate_paragraph += paragraph.text + "\n"

    # Add last bloc
    paragraph_list.append(concatenate_paragraph)

    return h2_list, paragraph_list


def create_file_if_inexistant(path):
    try:
        with open(
            path,
            "x",
        ) as f:
            pass
    except:
        pass
    return path

def try_create_dir(path):
    try:
        os.mkdir(path)
    except:
        pass


def is_step_achieved(directory, *integers):
    # For the book translation, we don't care about the steps
    if mains_vars.bookDoc != None:
        return True

    if not os.path.exists(directory):
        custom_log(f"is_step_achieved - Directory '{directory}' does not exist.", 4)
        return False

    for integer in integers:
        # Basically, a step is considered achieved its associated .txt file has been removed.
        pattern = re.compile(rf"^{integer}.*$")

        for filename in os.listdir(directory):
            # Check if the file name matches the pattern
            if pattern.match(filename):
                return False

    return True


def are_all_steps_achieved(directory):
    if not os.path.exists(directory):
        custom_log(
            f"are_all_steps_achieved - Directory '{directory}' does not exist.", 4
        )
        return (
            False  # return False brings the more secured / less error-source scenario
        )
    # All steps have been achieved if there are no .txt files in the directory
    for file in os.listdir(directory):
        return False
    return True
