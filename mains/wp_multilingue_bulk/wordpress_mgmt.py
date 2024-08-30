import base64
import sys

import requests

from content_creation.linkedList_textParts import *
from content_creation.topic import *
from helpers.files_mgmt import *
from helpers.strings_magnifier import *

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)
from unidecode import unidecode

from content_creation.openAI.openAI_text import *
from helpers.strings_magnifier import *

user = ""
password = ""
urls = []
langs = []
imageHolderUrl_base = ""
slugWpApiEndpoint = "/wp-json/wp/v2"
imageHolderUrl = imageHolderUrl_base + slugWpApiEndpoint
baseUrl = ""

wp_connection = ""
credentials = ""
token = ""
headers = ""

vignetteUrl = 100  # here because it's common
vignetteHasBeenDone = False


def initWpMgmt():
    global wp_connection
    global credentials
    global token
    global headers
    wp_connection = user + ":" + password
    credentials = user + ":" + password
    token = base64.b64encode(credentials.encode())
    headers = {"Authorization": "Basic " + token.decode("utf-8")}


def getAllProducts(lang):
    global wp_connection
    global headers

    api_url = baseUrl + lang + "/wp-json/wc/v3/products?per_page=100"

    try:
        response = requests.get(api_url, headers=headers)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            products = response.json()
            return products
        else:
            custom_log(
                f"Failed to retrieve products. Status code: {response.status_code}"
            )
            return None
    except Exception as e:
        custom_log(f"An error occurred: {e}")
        return None


def getProductCategories(lang):
    global wp_connection
    global headers

    api_url = baseUrl + lang + "/wp-json/wc/v3/products/categories?per_page=100"

    try:
        response = requests.get(api_url, headers=headers)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            categories = response.json()
            return categories
        else:
            custom_log(
                f"Failed to retrieve product categories. Status code: {response.status_code}"
            )
            return None
    except Exception as e:
        custom_log(f"An error occurred: {e}")
        return None


def getPostCategories(lang):
    global wp_connection
    global headers

    api_url = baseUrl + lang + "/wp-json/wp/v2/categories?per_page=100"

    try:
        response = requests.get(api_url, headers=headers)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            categories = response.json()
            return categories
        else:
            custom_log(
                f"Failed to retrieve post categories. Status code: {response.status_code}"
            )
            return None
    except Exception as e:
        custom_log(f"An error occurred: {e}")
        return None


def getPages(lang):
    global baseUrl
    global headers

    api_url = baseUrl + lang + "/wp-json/wp/v2/pages?per_page=100"

    try:
        response = requests.get(api_url, headers=headers)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            pages = response.json()
            return pages
        else:
            custom_log(f"Failed to retrieve pages. Status code: {response.status_code}")
            return None
    except Exception as e:
        custom_log(f"An error occurred: {e}")
        return None


def get_yoast_meta_description(lang, category_id):
    # Replace 'your_wp_site_url' with the actual URL of your WordPress site
    yoast_api_url = (
        baseUrl + lang + f"/wp-json/wpseo/v1/taxonomy/category/{category_id}"
    )

    try:
        yoast_response = requests.get(yoast_api_url)
        yoast_data = yoast_response.json()

        if "meta" in yoast_data and "description" in yoast_data["meta"]:
            return yoast_data["meta"]["description"]

    except Exception as e:
        custom_log(f"An error occurred while retrieving Yoast meta description: {e}")

    return None


def update_product(lang, updated_data, id):
    global headers

    # Replace 'your_wp_site_url' with the actual URL of your WordPress site
    api_url = baseUrl + lang + f"/wp-json/wc/v3/products/{id}"

    hasBeenDone = False

    while not hasBeenDone:
        try:

            custom_log("api_url : " + api_url)
            custom_log("updated_data : ")
            custom_log(updated_data)

            response = requests.put(api_url, json=updated_data, headers=headers)

            # Check if the update was successful (status code 200)
            if response.status_code == 200:
                custom_log(f"Product {id} updated successfully.")
                hasBeenDone = True
            else:
                custom_log(
                    f"Failed to update product {id}. Status code: {response.status_code}"
                )
        except Exception as e:
            custom_log(f"An error occurred trying to update product: {e}")


# def update_variable_product(lang, product_info):

#     api_url = baseUrl + lang + f'/wp-json/wc/v3/products/{product_info["id"]}'

#     # custom_log(product_info.keys())
#     # sys.exit(0)


#     # Check if the product is a variable product
#     if product_info['type'] == 'variable':
#         try:
#             # Retrieve variations of the variable product
#             variations_url = api_url + '/variations'
#             response = requests.get(variations_url, headers=headers)
#             variations = response.json()

#             # Iterate through variations
#             for variation in variations:
#                 # Update attribute names
#                 for attribute in variation.get('attributes', []):
#                     attribute['name'] = makeAnApiCall_Traduction_simple(attribute['name'], lang)
#                 # Update variation names
#                 variation['attributes'] = [
#                     {
#                         'name': attribute['name'],
#                         'option': makeAnApiCall_Traduction_simple(attribute['option'], lang)
#                     }
#                     for attribute in variation.get('attributes', [])
#                 ]

#                 # Keep the same prices as the original product variation
#                 original_variation_id = variation['variation_id']
#                 original_variation_url = variations_url + f'/{original_variation_id}'
#                 original_variation_response = requests.get(original_variation_url, headers=headers)
#                 original_variation_data = original_variation_response.json()

#                 variation['regular_price'] = original_variation_data['regular_price']
#                 variation['sale_price'] = original_variation_data['sale_price']

#             # Update the variations on the site
#             update_variations_response = requests.put(variations_url, json=variations, headers=headers)

#             # Check if the update was successful (status code 200)
#             if update_variations_response.status_code == 200:
#                 custom_log(f"Variations updated successfully.")
#             else:
#                 custom_log(f"Failed to update variations. Status code: {update_variations_response.status_code}")

#         except Exception as e:
#             custom_log(f"An error occurred trying to update variable product: {e}")


def update_attributes(lang, attribute_id, data):
    url = baseUrl + lang + f"/wp-json/wc/v3/products/attributes/{attribute_id}"
    response = requests.put(url, json=data, headers=headers)

    if response.status_code != 200:
        custom_log(f"Failed to update attribute. Status code: {response.status_code}")

    return response.json()


def update_variation(lang, product_id, variation_id, data):
    url = (
        baseUrl
        + lang
        + f"/wp-json/wc/v3/products/{product_id}/variations/{variation_id}"
    )
    response = requests.delete(url, json=data, headers=headers)
    if response.status_code == 200:
        custom_log(f"Variations deleted successfully.")
    else:
        custom_log(f"Failed to deleted variations. Status code: {response.status_code}")

    url = baseUrl + lang + f"/wp-json/wc/v3/products/{product_id}/variations"
    response = requests.post(url, json=data, headers=headers)
    if response.status_code != 200:
        custom_log(f"Failed to create variations. Status code: {response.status_code}")

    return response.json()


def update_variable_product_1_attributes(lang, api_url, product_info):
    response = requests.get(api_url, headers=headers)
    product = response.json()
    attributes = product["attributes"]

    attributes_list = []

    for attribute in attributes:

        options = attribute["options"]
        options_list = []
        for option in options:
            # colorTrad = makeAnApiCall_Traduction_simple(option, lang)
            # custom_log(colorTrad)
            options_list.append(makeAnApiCall_Traduction_simple(option, lang, True))

        attribute = {
            "id": attribute["id"],
            "position": attribute["id"],
            "visible": False,
            "variation": True,
            "name": makeAnApiCall_Traduction_simple(attribute["name"], lang, True),
            "options": options_list,
        }
        attributes_list.append(attribute)

    attributes = {"attributes": attributes_list}

    response = requests.put(api_url, json=attributes, headers=headers)

    if response.status_code == 200:
        custom_log(f"attributes updated successfully.")
    else:
        custom_log(f"Failed to update attributes. Status code: {response.status_code}")

    return attributes

    # # Iterate through attributes
    # for attribute in attributes:

    #     for attribute in attribute.get('attributes', []):
    #         data = {
    #             "name": makeAnApiCall_Traduction_simple(attribute['name'], lang)
    #         }
    #         update_attributes(lang, attribute['id'], data)

    #     # update_attribute(lang, product_info["id"], attribute['id'], attributes_json)


def update_variable_product_2_variations(
    lang, api_url, product_info, attributesUpdated
):

    # TODO : system with unique price for all variations

    # TODO : system threadé (delete)

    # TODO : batch updte (create)

    attributes = attributesUpdated["attributes"]

    numberOfAttributes = len(attributes)
    totalNumberOfVariations = 1
    optionsSize_list = []
    for attribute in attributes:
        optionsSize_list.append(len(attribute["options"]))
        totalNumberOfVariations *= len(attribute["options"])

    # delete all existing variations + save the price
    while True:
        variations_url = api_url + "/variations"
        response = requests.get(variations_url, headers=headers)
        variations = response.json()

        if len(variations) <= 0:
            break
        price = variations[0]["regular_price"]

        for variation in variations:

            url = (
                baseUrl
                + lang
                + f"/wp-json/wc/v3/products/{product_info['id']}/variations/{variation['id']}"
            )
            response = requests.delete(url, headers=headers)
            # if response.status_code == 200:
            #     custom_log(f"Variations deleted successfully.")
            # else:
            #     custom_log(f"Failed to deleted variations. Status code: {response.status_code}")

    for i in range(totalNumberOfVariations):

        attributes_list = []

        # Calculate the indices along each axis using modular arithmetic
        indices = []
        for j in range(numberOfAttributes - 1, -1, -1):
            axis_size = optionsSize_list[j]
            index = i % axis_size
            indices.insert(0, index)  # Insert at the beginning to maintain the order
            i //= axis_size

        # create the attributes list using indices, the matrix axis being the attributes
        attributesNb = 0
        for indice in indices:
            attributeToAdd = {
                "name": attributes[attributesNb]["name"],
                "option": attributes[attributesNb]["options"][indice],
            }
            attributes_list.append(attributeToAdd)

            attributesNb += 1

        data_json = {"regular_price": price, "attributes": attributes_list}

        url = (
            baseUrl + lang + f"/wp-json/wc/v3/products/{product_info['id']}/variations"
        )
        response = requests.post(url, json=data_json, headers=headers)
        if response.status_code == 201:
            custom_log(f"Variations created successfully.")
        else:
            custom_log(
                f"Failed to create variations. Status code: {response.status_code}"
            )

        # update_variation(lang, product_info["id"], variation['id'], data_json)


def update_variable_product(lang, product_info):

    api_url = baseUrl + lang + f'/wp-json/wc/v3/products/{product_info["id"]}'

    # Check if the product is a variable product
    if product_info["type"] == "variable":
        # try:
        attributesUpdated = update_variable_product_1_attributes(
            lang, api_url, product_info
        )
        update_variable_product_2_variations(
            lang, api_url, product_info, attributesUpdated
        )

        # except Exception as e:
        #     custom_log(f"An error occurred trying to update variable product: {e}")


def update_product_category(lang, updated_data):
    global headers
    category_id = updated_data["id"]

    # Replace 'your_wp_site_url' with the actual URL of your WordPress site
    api_url = baseUrl + lang + f"/wp-json/wc/v3/products/categories/{category_id}"

    hasBeenDone = False

    while not hasBeenDone:
        try:
            response = requests.put(api_url, json=updated_data, headers=headers)

            # Check if the update was successful (status code 200)
            if response.status_code == 200:
                custom_log(f"Product category {category_id} updated successfully.")
                hasBeenDone = True
            else:
                custom_log(
                    f"Failed to update product category {category_id}. Status code: {response.status_code}"
                )
        except Exception as e:
            custom_log(f"An error occurred trying to update product category: {e}")


def update_post_category(lang, updated_data):
    global headers
    category_id = updated_data["id"]

    # Replace 'your_wp_site_url' with the actual URL of your WordPress site
    api_url = baseUrl + lang + f"/wp-json/wp/v2/categories/{category_id}"

    hasBeenDone = False

    while not hasBeenDone:
        try:
            response = requests.put(api_url, json=updated_data, headers=headers)

            # Check if the update was successful (status code 200)
            if response.status_code == 200:
                custom_log(f"Post category {category_id} updated successfully.")
                hasBeenDone = True
            else:
                custom_log(
                    f"Failed to update post category {category_id}. Status code: {response.status_code}"
                )
        except Exception as e:
            custom_log(f"An error occurred trying to update post category: {e}")


def update_page(lang, updated_data):
    global headers
    page_id = updated_data["id"]

    # Replace 'your_wp_site_url' with the actual URL of your WordPress site
    api_url = baseUrl + lang + f"/wp-json/wp/v2/pages/{page_id}"

    hasBeenDone = False

    while not hasBeenDone:
        try:
            response = requests.put(api_url, json=updated_data, headers=headers)

            # Check if the update was successful (status code 200)
            if response.status_code == 200:
                custom_log(f"Page {page_id} updated successfully.")
                hasBeenDone = True
            else:
                custom_log(
                    f"Failed to update page {page_id}. Status code: {response.status_code}"
                )
        except Exception as e:
            custom_log(f"An error occurred trying to update page: {e}")
