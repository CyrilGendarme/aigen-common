import os
import sys

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(
    os.path.join(os.path.abspath(os.path.join(current_dir, os.pardir)), os.pardir)
)
sys.path.insert(1, baseApp_dir)

import openai

from mains.mains_vars import appContentDir

# Configure API Key with value read from locally-stored file
openai.api_key = ""


def readConfigFile():
    with open(os.path.join(appContentDir, "_config.txt"), "r") as file:
        config_data = file.readlines()
    for line in config_data:
        key, value = line.strip().split(" = ")
        if key == "openai.api_key":
            openai.api_key = value


readConfigFile()


# Set the models to use     -->    Doc complète : https://platform.openai.com/docs/models/overview  -  https://platform.openai.com/docs/models/gpt-4o
model_engine_text = "gpt-4o-2024-08-06"
# model_engine_text = "gpt-4o-mini"
# Second model used for very simple translation, where cheap model is enough
model_engine_text_2 = "gpt-3.5-turbo-16k"

instruct_model = "gpt-3.5-turbo-instruct"

tokenLimit = 3000  # 100 token +/- = 70 mots
modelTemp = (
    0.6  # 0 à  1    Correspond au degré d'originalité/risque, 0 étant le minimum
)
presence_penalty = 0.5  # de -2 à 2 , une valeur positive augmentant la possibilité de parler de sujets différents dans sa réponse
frequency_penalty = 1.4  # de -2 à 2 , une valeur positive augmentant la possibilité d'utiliser des tournures de phrases différentes


introSize = 60
minChapterSize = 30
maxChapterSize = 30


######### OpenAI Image generation specific ########

imageInstruction = "Create a visual representation of that topic : "
imageSize = "1024x1024"  # 256x256, 512x512 or 1024x1024 pixels
imageModel = "dall-e-3"

######### OpenAI Text generation specific ########

introSize = 60
minChapterSize = 30
maxChapterSize = 30

minChapterNum = 4
maxChapterNum = 7

imageStyle = ""
txtAuthorStyle = ""
titlePrompt = ""
introPrompt = ""
chapterPrompt = ""
chapterContentPrompt = ""
addListPrompt = ""
tableOfContent = ""
textOptimization = ""
blogName = ""


fullContentPrompt = "You're the best SEO copywriter in the world. Write a complete blog post on this topic: $$$.\nHere is the list of $$$ chapters of the blog post:\n$$$\n\nHere's a list of conditions to respect:Don't talk about yourself.\nDon't talk about SEO.Put chapter titles between <h2> </h2> tags. (example: <h2>title</h2>)\nDon't add chapters other than those I've indicated. In particular, don't add an introduction.\n"
fullContentPrompt += "If that's relevant, add some facts and datas.\n Take a positive and informative tone.\n"
fullContentPrompt += "The grammar and spellings must be perfect.\n All these conditions are essential. Repeat until you get it right."
