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

    # if no topics, we stop the process
    if not mains_vars.topics:
        return False

    cnt = 0
    for _topic in mains_vars.topics:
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
                try:
                    with open(
                        os.path.join(
                            actual_config.mainPath,
                            str(cnt),
                            "scheduled_steps",
                            "1_chapters.txt",
                        ),
                        "x",
                    ) as f:
                        pass
                except:
                    pass

                try:
                    with open(
                        os.path.join(
                            actual_config.mainPath,
                            str(cnt),
                            "scheduled_steps",
                            "2_base_text.txt",
                        ),
                        "x",
                    ) as f:
                        pass
                except:
                    pass

                try:
                    with open(
                        os.path.join(
                            actual_config.mainPath,
                            str(cnt),
                            "scheduled_steps",
                            "3_translations.txt",
                        ),
                        "x",
                    ) as f:
                        pass
                except:
                    pass

                try:
                    with open(
                        os.path.join(
                            actual_config.mainPath,
                            str(cnt),
                            "scheduled_steps",
                            "4_vignette",
                        ),
                        "x",
                    ) as f:
                        pass
                except:
                    pass

                try:
                    with open(
                        os.path.join(
                            actual_config.mainPath,
                            str(cnt),
                            "scheduled_steps",
                            "5_images",
                        ),
                        "x",
                    ) as f:
                        pass
                except:
                    pass

                try:
                    with open(
                        os.path.join(
                            actual_config.mainPath,
                            str(cnt),
                            "scheduled_steps",
                            "6_outboundLinks",
                        ),
                        "x",
                    ) as f:
                        pass
                except:
                    pass
        try:
            path2 = os.path.join(actual_config.mainPath, str(cnt), "mainImage")
            os.mkdir(path2)
        except:
            pass

        try:
            path2 = os.path.join(actual_config.mainPath, str(cnt), "contentImages")
            os.mkdir(path2)
        except:
            pass

        try:
            with open(
                os.path.join(actual_config.mainPath, str(cnt), "product.txt"), "x"
            ) as f:
                pass
        except:
            pass

        try:
            with open(
                os.path.join(
                    actual_config.mainPath, str(cnt), "outboundLinks_common.txt"
                ),
                "x",
            ) as f:
                pass
        except:
            pass

        for lang in wordpress_mgmt.langs:
            try:
                with open(
                    os.path.join(
                        actual_config.mainPath,
                        str(cnt),
                        "outboundLinks_" + lang + ".txt",
                    ),
                    "x",
                ) as f:
                    pass
            except:
                pass

        try:
            chaptersStaticFile = os.path.join(
                actual_config.mainPath, str(cnt), "chapters.txt"
            )

            with open(chaptersStaticFile, "x") as f:
                pass
        except:
            pass

        # generate topic (custom class)
        topic = aTopic(cnt, _topic, listOfCategoryIds[cnt - 1])

        mains_vars.topic_list.append(topic)

    return True


def undoTasks():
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
