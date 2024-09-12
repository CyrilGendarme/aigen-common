import os
import sys

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)
import shutil

import content_publishing.wordpress_mgmt as wordpress_mgmt
import mains.mains_vars as mains_vars
import sites_config.actual_config as actual_config
from content_creation.topic import aTopic
from helpers.files_mgmt import *


def doTasks():

    listOfCategoryIds = []
    mains_vars.title_list = []
    mains_vars.topics = []
    mains_vars.topics = readlLines_inTxtFile(actual_config.themeTxtFile)

    # FIXME just added this line (29/08). Any reason why it wasn't there ?
    mains_vars.topic_list =  []

    # if no topics, we stop the process
    if not mains_vars.topics:
        return False

    cnt = 0
    for _topic in mains_vars.topics:

        # Replace delimiter to handle libreoffice hyphen character
        _topic = _topic.replace("–", "-")

        if " - " in _topic:
            tokens = _topic.split(" - ")
            mains_vars.title_list.append(tokens[1])
            mains_vars.topics[cnt] = tokens[0]
            if len(tokens) > 2:
                listOfCategoryIds.append(int(tokens[2]))
            else:
                listOfCategoryIds.append(0)  # for monolingue webstie = LPDB
                
        else:
            mains_vars.title_list.append(_topic)
        cnt += 1

    cnt = 0
    for _topic in mains_vars.topics:
        cnt += 1

        # Create the folder and files
        try:
            path = os.path.join(actual_config.mainPath, str(cnt))
            os.mkdir(path)
        except:
            pass

        if actual_config.isScheduled:
            scheduled_steps_folder_exists = False
            try:
                path2 = os.path.join(
                    actual_config.mainPath, str(cnt), "scheduled_steps"
                )
                os.mkdir(path2)
            except:
                scheduled_steps_folder_exists = True

            if not scheduled_steps_folder_exists:

                create_file_if_inexistant(
                    os.path.join(
                        actual_config.mainPath,
                        str(cnt),
                        "scheduled_steps",
                        "1_chapters",
                    )
                )

                create_file_if_inexistant(
                    os.path.join(
                        actual_config.mainPath,
                        str(cnt),
                        "scheduled_steps",
                        "2_base_text",
                    )
                )

                create_file_if_inexistant(
                    os.path.join(
                        actual_config.mainPath,
                        str(cnt),
                        "scheduled_steps",
                        "3_translations",
                    )
                )

                create_file_if_inexistant(
                    os.path.join(
                        actual_config.mainPath,
                        str(cnt),
                        "scheduled_steps",
                        "4_vignette",
                    )
                )

                create_file_if_inexistant(
                    os.path.join(
                        actual_config.mainPath,
                        str(cnt),
                        "scheduled_steps",
                        "5_images",
                    )
                )

                create_file_if_inexistant(
                    os.path.join(
                        actual_config.mainPath,
                        str(cnt),
                        "scheduled_steps",
                        "6_outboundLinks",
                    )
                )
        try_create_dir(os.path.join(actual_config.mainPath, str(cnt), "mainImage"))

        try_create_dir(os.path.join(actual_config.mainPath, str(cnt), "contentImages"))

        create_file_if_inexistant(
            os.path.join(actual_config.mainPath, str(cnt), "product.txt")
        )

        create_file_if_inexistant(
            os.path.join(actual_config.mainPath, str(cnt), "outboundLinks_common.txt")
        )

        for lang in wordpress_mgmt.langs:
            create_file_if_inexistant(
                os.path.join(
                    actual_config.mainPath,
                    str(cnt),
                    "outboundLinks_" + lang + ".txt",
                )
            )

        create_file_if_inexistant(
            os.path.join(actual_config.mainPath, str(cnt), "chapters.txt")
        )

        # generate topic (custom class)
        topic = aTopic(cnt, _topic, listOfCategoryIds[cnt - 1])

        mains_vars.topic_list.append(topic)

    return True


def remove_dirs_if_all_finished():
    cnt = 0
    with open(actual_config.themeTxtFile, "r+") as file:
        file.truncate(0)
    for _topic in mains_vars.topics:
        cnt += 1
        try:
            path = os.path.join(actual_config.mainPath, str(cnt))
            shutil.rmtree(path)
        except:
            pass
