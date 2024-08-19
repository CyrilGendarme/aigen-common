import sys

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)
import mains.generate_blog_post_steps.chose_website as chose_website
import mains.generate_blog_post_steps.create_content as create_content
import mains.mains_vars as mains_vars
from content_creation.linkedList_textParts import *
from content_creation.openAI.openAI_image import *
from content_creation.openAI.openAI_text import *
from content_creation.topic import *
from content_publishing.shopify_mgmt import *
from helpers.files_mgmt import *
from ui import *

hasCollectionImage = False


chose_website.doTasks("LIVRE TRAD")


doc = mains_vars.bookDoc


afterTitle = False
title = ""

for paragraph in doc.paragraphs:

    if paragraph.text == "":
        break

    if "Heading 1" in paragraph.style.name:
        title += paragraph.text

    elif "Heading 2" in paragraph.style.name:
        title += paragraph.text

    elif paragraph.style.name == "Normal":
        title += paragraph.text

    elif paragraph.style.name == "Table of Contents":
        title += paragraph.text


topic = aTopic(0, title, 0)
# topic.add_title(title)


create_content.doTasks_livreTrad(topic)
