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
    custom_log("Another instance is running. Exiting.", 1)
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
            create_content.doTasks()
            publish_post.doTasks()

        else:
            custom_log("NOTHING FOR WEBSITE : " + website, 3)

finally:
    os.remove(lock_file)
    custom_log("Lock file removed.", 1)
