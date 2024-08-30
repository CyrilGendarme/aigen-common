import os
import sys

from helpers.debugging import custom_log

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
            if line != "" and line != " " and line != "\n":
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

    for h2 in h2_list:
        doc.add_heading(h2, 2)
        paragraph = paragraph_list.pop(0)
        for paragraph_part in paragraph:
            doc.add_paragraph(paragraph_part)

    doc.save(wordDocPath)

    return doc


def copy_directory_recursive(src, dst):
    # Check if the source directory exists
    if not os.path.exists(src):
        custom_log(f"copy_directory_recursive - Source directory '{src}' does not exist.", 4)
        return

    # Check if the destination directory exists, create it if not
    if not os.path.exists(dst):
        os.makedirs(dst)

    # Copy the contents of the source directory to the destination directory
    for item in os.listdir(src):
        s = os.path.join(src, item)
        d = os.path.join(dst, item)
        if os.path.isdir(s):
            shutil.copytree(s, d, dirs_exist_ok=True)
        else:
            shutil.copy2(s, d)


def remove_directory_contents(directory):
    # Check if the directory exists
    if not os.path.exists(directory):
        custom_log(f"remove_directory_contents - directory '{directory}' does not exist.", 4)
        return

    # Remove all the contents of the directory
    for item in os.listdir(directory):
        item_path = os.path.join(directory, item)
        if os.path.isdir(item_path):
            shutil.rmtree(item_path)
        else:
            os.remove(item_path)


def list_first_level_directories(directory):
    # Check if the directory exists
    if not os.path.exists(directory):
        custom_log(f"list_first_level_directories - Directory '{directory}' does not exist.", 4)
        return []

    # List first-level elements and filter only directories
    directories = [
        name
        for name in os.listdir(directory)
        if os.path.isdir(os.path.join(directory, name))
    ]

    return directories


def file_exists(folder, filename):
    file_path = os.path.join(folder, filename)
    return os.path.exists(file_path)


def create_file_if_inexistant(path):
    try:
        with open(
            path,
            "x",
        ) as f:
            pass
    except:
        pass


def try_create_dir(path):
    try:
        os.mkdir(path)
    except:
        pass


def is_step_achieved(directory, *integers):
    if not os.path.exists(directory):
        custom_log(f"is_step_achieved - Directory '{directory}' does not exist.", 4)
        return False
    
    for integer in integers:
        # Basically, a step is considered achieved its associated .txt file has been removed.
        pattern = re.compile(rf"^{integer}.*$")

        for filename in os.listdir(directory):
            # Check if the file name matches the pattern
            if pattern.match(filename):
                # custom_log(f"step nb{integer} not achieved")
                return False

    # custom_log(f"step nb{integer} achieved")
    return True


def are_all_steps_achieved(directory):
    if not os.path.exists(directory):
        custom_log(f"are_all_steps_achieved - Directory '{directory}' does not exist.", 4)
        return (
            False  # return False brings the more secured / less error-source scenario
        )
    # All steps have been achieved if there are no .txt files in the directory
    for file in os.listdir(directory):
        return False
    return True
