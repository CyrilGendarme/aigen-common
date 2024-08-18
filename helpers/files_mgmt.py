import os
import sys

from helpers.debugging import log_error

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


def copy_directory_recursive(src, dst):
    # Check if the source directory exists
    if not os.path.exists(src):
        print(f"Source directory '{src}' does not exist.")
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
        print(f"directory '{directory}' does not exist.")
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
        print(f"Directory '{directory}' does not exist.")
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


def is_step_achieved(directory, integer):
    if not os.path.exists(directory):
        print(f"Directory '{directory}' does not exist.")
        return False

    # Basically, a step is considered achieved its associated .txt file has been removed.
    pattern = re.compile(rf"^{integer}.*$")

    for filename in os.listdir(directory):
        # Check if the file name matches the pattern
        if pattern.match(filename):
            # log_error(f"step nb{integer} not achieved")
            return False

    # log_error(f"step nb{integer} achieved")
    return True


def are_all_steps_achieved(directory):
    if not os.path.exists(directory):
        print(f"Directory '{directory}' does not exist.")
        return (
            False  # return False brings the more secured / less error-source scenario
        )
    # All steps have been achieved if there are no .txt files in the directory
    for file in os.listdir(directory):
        return False
    return True


def all_steps_achieved(directory):
    # The goal here is to check if a topic is ready to be published

    if not os.path.exists(directory):
        print(f"Directory '{directory}' does not exist.")
        return (
            False  # return False brings the more secured / less error-source scenario
        )

    for filename in os.listdir(directory):
        base_name = os.path.splitext(filename)[0]

        return True

    return False
