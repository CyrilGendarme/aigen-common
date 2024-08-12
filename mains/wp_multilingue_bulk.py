import os
import sys
sys.path.insert(1, 'C:\Programmation\projets\BlogArticleAiGen')
import sites_config.actual_config as actual_config
from content_creation.topic import *
from helpers.files_mgmt import *
from content_creation.linkedList_textParts import *
from content_publishing.shopify_mgmt import *
import threading
from ui import *
import mains.generate_blog_post_steps.chose_website as chose_website
from content_creation.openAI.openAI_image import *
from content_creation.openAI.openAI_text import *
from time import *



#####################################
############### CONFIG ##############
#####################################
websites = ["MINIMAL"]
langToTranslate = ["lt"]  
# langToTranslate = ["za", "zh", "ru"]
listOfPageSlugsToExcludeFromTrad=["cookies", "legal", "privacy", "refunds-returns"]
hasToTranslateTitle=True
productToRedo=[]
justRedoProductAttributes=False
#####################################



def createSlugFromTitle(baseSlug, title):
    try:
        slug = title.lower()
        slug = title.replace(" ", "-")
        slug = title.replace("'", "-")
        slug = title.replace("\'", "-")
        slug = title.replace("\"", "-")
    except:
        slug = baseSlug
    return slug



def myTasks_products(termInfo, lang, desc, title=None):

    print("Will be launched for : " + termInfo['name'] + " - " + lang)
    
    data = {}
    
    if not justRedoProductAttributes:
        
        global hasToTranslateTitle

        if (hasToTranslateTitle):
            data['name'] = makeAnApiCall_Traduction_simple(title, lang, True)
            data['slug'] = createSlugFromTitle(termInfo['slug'], data['name'])

        desc = makeAnApiCall_Traduction_wpProduct(desc, data['name'], lang)
        
        data['description'] = desc

        metadesc = create_meta_desc_from_desc(desc)

        data['yoast_meta_description'] = metadesc
        data['wpseo_metadesc'] = metadesc

        wordpress_mgmt.update_product(lang, data, termInfo['id'])
    
    
    wordpress_mgmt.update_variable_product(lang, termInfo)
    
    
    print("Has been published for : " + termInfo['name'] + " - " + lang)
    



def myTasks_post_categories(termInfo, lang, desc, title=None):

    print("Will be launched for : " + termInfo['name'] + " - " + lang)
    
    desc = makeAnApiCall_Traduction_simple(desc, lang)
    termInfo['description'] = desc
    title = makeAnApiCall_Traduction_simple(title, lang, True)
    termInfo['name'] = title
    slug = createSlugFromTitle(termInfo['slug'], title)
    termInfo['slug'] = slug

    termInfo['yoast_meta_description'] = create_meta_desc_from_desc(desc)
    
    termInfo['wpseo_metadesc'] = create_meta_desc_from_desc(desc)
    
    wordpress_mgmt.update_post_category(lang, termInfo)
    print("Has been published for : " + termInfo['name'] + " - " + lang)
    




def myTasks_product_categories(termInfo, lang, desc, title=None):

    print("Will be launched for : " + termInfo['name'] + " - " + lang)
    
    desc = makeAnApiCall_Traduction_simple(desc, lang)
    termInfo['description'] = desc
    title = makeAnApiCall_Traduction_simple(title, lang, True)
    termInfo['name'] = title
    slug = createSlugFromTitle(termInfo['slug'], title)
    termInfo['slug'] = slug
    

    termInfo['yoast_meta_description'] = create_meta_desc_from_desc(desc)
    
    termInfo['wpseo_metadesc'] = create_meta_desc_from_desc(desc)
    
    wordpress_mgmt.update_product_category(lang, termInfo)
    print("Has been published for : " + termInfo['name'] + " - " + lang)
    





def myTasks_pages(termInfo, lang):
        
    print("Will be launched for : " + termInfo['title'] + " - " + lang)
    
    title = makeAnApiCall_Traduction_simple(termInfo['title'], lang, True)
    termInfo['title'] = title
    if term['slug'] not in listOfPageSlugsToExcludeFromTrad:
        slug = createSlugFromTitle(termInfo['slug'], title)
        termInfo['slug'] = slug
    
    print(termInfo)

    wordpress_mgmt.update_page(lang, termInfo)
    print("Has been published for : " + termInfo['title'] + " - " + lang)
    




for website in websites:
   

    actual_config.setPaths(website)
    
    chose_website.doTasks(website)


    wordpress_mgmt.initWpMgmt()
    
    for lang in langToTranslate:
        
        # products = wordpressMgmt.getAllProducts(lang)
        # for product in products:
                
            
        #     if (len(productToRedo) > 0 and product['name'] not in productToRedo):
        #         continue
            
        #     product_info = {
        #         'id': product['id'],
        #         'name': product['name'],
        #         'description': product['description'],
        #         'slug': product['slug']
        #     }
            
            
        #     thread = threading.Thread(target=myTasks_products, args=(product, lang, product['description'], product['name'], ))
        #     thread.start()
            

        
        
        if (not justRedoProductAttributes):
        
            # terms  = wordpressMgmt.getProductCategories(lang)
            # for term in terms:
            #     term_info = {
            #         'id': term['id'],
            #         'name': term['name'],
            #         'description': term['description'],
            #         'slug': term['slug']
            #     }

            #     # yoast_meta_description = wordpressMgmt.get_yoast_meta_description(term['id'])
            #     # term_info['yoast_meta_description'] = yoast_meta_description

            #     thread = threading.Thread(target=myTasks_product_categories, args=(term_info, lang, term['description'], term['name'], ))
            #     thread.start()
                    
                    
                    
            terms  = wordpress_mgmt.getPostCategories(lang)
            for term in terms:
            
                print(term)
                
                os._exit(0)
            
            
                term_info = {
                    'id': term['id'],
                    'name': term['name'],
                    'description': term['description'],
                    'slug': term['slug']
                }
                
                # yoast_meta_description = wordpressMgmt.get_yoast_meta_description(term['id'])
                # term_info['yoast_meta_description'] = yoast_meta_description

                thread = threading.Thread(target=myTasks_post_categories, args=(term_info, lang, term['description'], term['name'], ))
                thread.start()
                
                
            terms  = wordpress_mgmt.getPages(lang)
            for term in terms:
                
                     
                term_info = {
                    'id': term['id'],
                    'title': term['title']['rendered'],
                    'slug': term['slug']
                }

                thread = threading.Thread(target=myTasks_pages, args=(term_info, lang ))
                thread.start()
                    
                    
                
                
        
        #Have to do lang by lang, cuz wordpressMgmt.py have global var for credentials put in the request header
        for thread in threading.enumerate():
            if thread != threading.current_thread():
                thread.join()
                
        print("all threads finished for " + website)


os._exit(0)

