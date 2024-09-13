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
        chose_website.doTasks(website)
        directories.doTasks()

        # test done to stop here if no post topics to create content for
        if len(mains_vars.topics) > 0:
            custom_log("WILL DO FOR WEBSITE : " + website, 3)

            # sleeps of the create_content can be bypassed if no content to create
            if not mains_vars.all_topics_already_finished:
                create_content.doTasks()
            else:
                create_content.just_generate_chapters_lists_and_images()

            publish_post.doTasks()

finally:
    os.remove(lock_file)
    custom_log("Lock file removed.", 1)
