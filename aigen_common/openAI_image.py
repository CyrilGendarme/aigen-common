import sys
import time

import openai

import aigen_common.openAI_config as openAI_config
import aigen_common.vars as vars
from submodules.python_helpers.helpers_python.debugging import custom_log
from submodules.python_helpers.helpers_python.strings_magnifier import (
    remove_X_char_before_chapter_title,
)

# from linkedList_textParts import *
# from topic import *
# from content_publishing.shopify_mgmt import addImageAsAsset_and_getPublicURL
# from content_publishing.wordpress_mgmt import cgenWp_publishImageAndGetUrlSlug
# from helpers.debugging import *
# from helpers.files_mgmt import *
# from helpers.strings_magnifier import *
# from sites_config.actual_config import *


# Trying to get the better result possible from the API
def optimizePrompt(imageName):
    if imageName.startswith("x "):
        imageName = imageName[2:]
    if ":" in imageName:
        tokens = imageName.split(":")
        imageName = tokens[-1]
    return imageName


# Avoid words that are forbidden by the OpenAI API
def avoidForbiddenWord(imageName):
    if "Isis" in imageName:
        imageName = "egyptian woman diety"
    elif "Cho Ku Rei" in imageName:
        imageName = "mystical japanese symbol"
    elif "slave" in imageName:
        imageName = "antiquity european religion and dieties"
    elif "body painting" in imageName:
        imageName = "painting art"
    return imageName


def makeAnApiCall_Image(topic, imageName, cnt):
    vars.has_created_content = True
    hasBeenDone = False
    imageName = remove_X_char_before_chapter_title(imageName)
    imageName = optimizePrompt(imageName)
    imageName = avoidForbiddenWord(imageName)
    timeToSleep = 5

    promptTxt = (
        "("
        + openAI_config.imageStyle
        + "). "
        + openAI_config.imageInstruction
        + imageName
    )

    while not hasBeenDone:
        try:
            response = openai.Image.create(
                model=openAI_config.imageModel,
                prompt=promptTxt,
                n=1,
                size=openAI_config.imageSize,
            )
            hasBeenDone = True
            image_url = response["data"][0]["url"]
        except openai.error.RateLimitError:
            time.sleep(20)
        except openai.error.APIError:
            custom_log("APIError -->   " + imageName, 3, timeToSleep)
            timeToSleep = timeToSleep + 2
        except openai.error.InvalidRequestError as e:
            custom_log(" InvalidRequestError : " + promptTxt, 4)
        except openai.error.ServiceUnavailableError as e:
            custom_log("ServiceUnavailableError  :  " + str(e), 3, 2)
        except Exception as e:
            custom_log("prompt problématique : " + imageName, 4)
            sys.exit(1)

    topic.nbOfImageThreadRunning -= 1
    return image_url
