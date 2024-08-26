# Automated content generation using OpenAI API

## Installation of the required libs
pip install python-docx
pip install bs4
pip install unidecode
pip install googlesearch-python
pip install ShopifyAPI
sudo apt install python3-tk 
pip install ttkthemes

***Older versions need to be used untill legacy code (mostly exceptions mgmt). Once it will be ok, will have to upgrade these has been removed***
pip install openai==0.28.1
pip install langchain==0.0.330

## Run it as a CRON job
in CLi: crontab e
* * * * * /usr/bin/python3 /pathToProject/aigen-content-generator/mains/generate_blog_post.py >> /pathToProjects/aigen-content-generator/log.txt 2>&1

## What it does?

### Generation of blog posts
Full content creation from a main keyword/idea : will generate chapters list, content, images.
Posting of the content created.

### Creation of books 
Creation of books that can be multiple hundreds pages long, with perfect spelling.
Tested in 29 different languages with good results.

### Translation of content
Will translate any book or WordPress blog post in the desired language.


## Techs implied
- Multi-threaded Python desktop application
- OpenAI, WordPress and Shopify API's are interfaces
- Prompt engineering
- Linux cron tasks
- Continuous deployements
- SysAdmin
