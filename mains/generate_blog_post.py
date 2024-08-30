import os
import sys

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)

import mains.generate_blog_post_steps.chose_website as chose_website
import mains.generate_blog_post_steps.create_content as create_content
import mains.generate_blog_post_steps.directories as directories
import mains.generate_blog_post_steps.publish_post as publish_post
import mains.mains_vars as mains_vars
import sites_config.actual_config as actual_config
from helpers.files_mgmt import *
from ui import *

lock_file = "/tmp/aigen-content-generator.lock"

websites = [
    "INVITE",
    "LPDB",
    "BELGAE",
    "INVESTSENSEI",
    "CGEN",
    "MINIMAL",
    "SENSEI_EDITIONS",
]

if os.path.exists(lock_file):
    custom_log("Another instance is running. Exiting.", 3)
    sys.exit()

open(lock_file, "w").close()

try:
    for website in websites:

        mains_vars.resetmains_vars()

        actual_config.setPaths(website)

        if (
            len(readlLines_inTxtFile(actual_config.themeTxtFile)) > 0
        ):  # test done to stop here if not post topics in theme.txt

            custom_log("WILL DO FOR WEBSITE : " + website, 3)

            chose_website.doTasks(website)

            directories.doTasks()

            if not noTopicHaveStaticChapters:
                if not actual_config.isScheduled:
                    createBlockingPopUp_static_chapters()
                if mains_vars.hasCollectionImage and not actual_config.isScheduled:
                    createBlockingPopUp_willHaveCollectionImages()

            create_content.doTasks()

            if not actual_config.isScheduled:
                createBlockingPopUp(
                    "FILE(S) READY  -->",
                    "1) Relire les textes\n2) ajouter les images de la vignette\n3) ajouter les id produits\n4) ajouter les outbound links",
                )

            publish_post.doTasks()

            if not actual_config.isScheduled:
                createBlockingPopUp_finished(
                    "FINI !",
                    "Il reste à : \n1) Mettre majuscules au titre\n2) Virer les paragraphes foirées \n3) Checker outbound links\n4) Ajouter les listes\n\n\n Ne clic que si tout est ok !",
                )

        else:
            custom_log("NOTHING FOR WEBSITE : " + website, 3)

finally:
    os.remove(lock_file)
    custom_log("Lock file removed.", 4)
