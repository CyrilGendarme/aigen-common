import os

from docx import Document
from docx.enum.text import WD_BREAK
from docx.shared import Inches

from content_creation.openAI.openAI_text import *

from mains.mains_vars import appContentDir, pathToBookDir

mainPath = pathToBookDir
imagePath = os.path.join(pathToBookDir, "images")

tousDroitsReserves_dict = {
    "en": "All rights reserved",
    "nl": "Alle rechten voorbehouden",
    "de": "Alle Rechte vorbehalten",
    "es": "Todos los derechos reservados",
    "it": "Tutti i diritti riservati",
    "pt": "Todos os direitos reservados",
    "jp": "全著作権所有",
    "zh": "版权所有",
    "se": "Alla rättigheter förbehållna",
    "dk": "Alle rettigheder forbeholdes",
    "no": "Alle rettigheter reservert",
    "ir": "Gach ceart ar cosaint",
    "fi": "Kaikki oikeudet pidätetään",
    "pl": "Wszelkie prawa zastrzeżone",
    "ca": "Tots els drets reservats",
    "lu": "All Rechter reservéiert",
}


def save_in_case_shit_happens(content_docx, save_docx):
    docx = Document(content_docx)
    docx.save(save_docx)


def merge_content_with_style(content_docx, style_docx, output_docx):
    # Load the replacement document
    replacement_doc = Document(style_docx)

    # Save the replacement document to the output path
    replacement_doc.save(output_docx)

    # Load the output document to perform content replacement
    output_doc = Document(output_docx)

    # Load the source document
    source_doc = Document(content_docx)

    # Clear existing content of the output document
    for paragraph in output_doc.paragraphs:
        paragraph.clear()

    # Copy content from source document to output document
    for paragraph in source_doc.paragraphs:
        # Check if the style exists in the source document
        if paragraph.style.name in source_doc.styles:
            output_doc.add_paragraph(
                paragraph.text, style=paragraph.style.name
            )
        else:
            # If the style doesn't exist, use a default style
            output_doc.add_paragraph(paragraph.text)

    # Save the modified document
    output_doc.save(output_docx)


def remove_empty_lines(docx_path):
    # Load the document
    doc = Document(docx_path)

    count = 0

    # Iterate through paragraphs in reverse order and remove empty paragraphs
    for paragraph in reversed(doc.paragraphs):
        # Check if the paragraph is empty or contains only white spaces
        if not paragraph.text.strip():
            # Remove the paragraph
            p = paragraph._element
            p.getparent().remove(p)
        else:
            count += 1

    # Save the modified document
    doc.save(docx_path)


def add_page_break_before_h1(docx_path):
    # Load the document
    doc = Document(docx_path)

    # Iterate through paragraphs
    for i, paragraph in enumerate(doc.paragraphs):
        if i < 4:
            continue

        # Check if the paragraph is a heading level 1
        if "Heading 1" in paragraph.style.name:
            # Check if the previous paragraph exists and is not empty
            if i > 0 and doc.paragraphs[i - 1].text.strip():
                # Insert a page break before the heading level 1 paragraph
                paragraph.insert_paragraph_before("\n", style=None).runs[0].add_break(
                    WD_BREAK.PAGE
                )

    # Save the modified document
    doc.save(docx_path)


def get_docx_title(docx_path):
    # Load the document
    doc = Document(docx_path)

    # Initialize a list to store paragraphs
    content_list = []

    # Find all paragraphs in the document
    for paragraph in doc.paragraphs:
        if paragraph.text != "":
            content_list.append(paragraph.text)
        if len(content_list) == 3:
            break

    # If there are no paragraphs, return
    if not content_list:
        custom_log("No content found in the document.", 0)
        return

    if len(content_list) == 3:
        del content_list[1]
    elif len(content_list) == 1:
        if " - " in content_list[0]:
            content_list = content_list[0].split(" - ")
        elif "-" in content_list[0]:
            content_list = content_list[0].split("-")
        else:
            custom_log('No "-" found in the title.')
            sys.exit(0)
        del content_list[1]
    else:
        custom_log("len(content_list) is bullshit")
        sys.exit(0)

    return content_list


def add_firstPages(docx_path, title1, title2, tousDroitsReserves):
    # Load the original document
    original_doc = Document(docx_path)

    # Create a new document
    new_doc = Document()

    # Add the desired content at the beginning of the new document
    new_doc.add_heading(title1, 1)
    new_doc.add_heading("-", 1)
    new_doc.add_heading(title2, 1)
    new_doc.add_paragraph(tousDroitsReserves)
    new_doc.add_paragraph("Copyright 2024 @ Cyril Gendarme")

    # Copy the content from the original document to the new document
    for paragraph in original_doc.paragraphs:
        # new_doc.add_paragraph(paragraph.text, style=paragraph.style)

        # Check if the style exists in the source document
        if paragraph.style.name in original_doc.styles:
            new_doc.add_paragraph(paragraph.text, style=paragraph.style.name)
        else:
            # If the style doesn't exist, use a default style
            new_doc.add_paragraph(paragraph.text)

    # Save the modified document
    new_doc.save(docx_path)


def addFirstPages_spacing(docx_path):

    doc = Document(docx_path)
    # Iterate through paragraphs

    paragraph = doc.paragraphs[5]
    paragraph.insert_paragraph_before("\n", style=None).runs[0].add_break(WD_BREAK.PAGE)

    paragraph = doc.paragraphs[3]
    paragraph.insert_paragraph_before("\n", style=None).runs[0].add_break(WD_BREAK.PAGE)
    paragraph.insert_paragraph_before(
        "\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n"
    )

    paragraph = doc.paragraphs[0]
    paragraph.insert_paragraph_before("\n\n\n")

    doc.save(docx_path)


def extract_number(filename):
    return int(re.search(r"\d+", filename).group())


def addImages(contentDocx):
    global imagePath
    i = []
    images = []

    for dirpath, dirnames, filenames in os.walk(imagePath):
        i.extend(filenames)
        break

    # If no images to add, don't add these
    if len(i) == 0:
        return

    for imgs in i:
        images.append(imagePath + imgs)

    images = sorted(images, key=extract_number)

    doc = Document(contentDocx)

    indice = 0

    # Iterate through paragraphs in reverse order (to allow dynamic content insertion)
    # and ignore empty paragraphs
    for paragraph in reversed(doc.paragraphs):

        # Check if the paragraph is empty or contains only white spaces
        if paragraph.style.name.startswith("Heading 1"):
            indice += 1

            image_path = images.pop()
            run = paragraph.add_run()
            run.add_break()
            run.add_break()
            run.add_picture(image_path, width=Inches(1.7))
            run.add_break()
            paragraph.alignment = 1

        if len(images) == 0:
            break

    # Save the modified document
    finalDocx = contentDocx.replace(".docx", "") + "_final.docx"
    doc.save(finalDocx)


def do_tasks(lang, result_path):
    # get base path (parent of src folder)     ->   then src path (with only document in it)
    last_backslash_index = result_path.rfind(os.path.sep)
    if last_backslash_index != -1:
        mainPath = result_path[:last_backslash_index]
    docx_path = os.path.join(mainPath + "trad.docx")
    savestate = os.path.join(mainPath + "trad_savestate.docx")
    result_path = mainPath  # temp, before removing the last backslash

    last_backslash_index = mainPath.rfind(os.path.sep)
    if last_backslash_index != -1:
        mainPath = mainPath[:last_backslash_index]
    files = os.listdir(os.path.join(mainPath + "src"))
    style_path = os.path.join(mainPath, "src", files[0])

    titles = get_docx_title(style_path)
    title_1 = makeAnApiCall_Traduction_simple(titles[0], lang)
    title_2 = makeAnApiCall_Traduction_simple(titles[1], lang)

    result_path = os.path.join(result_path, title_1 + ".docx")

    save_in_case_shit_happens(docx_path, savestate)
    add_firstPages(docx_path, title_1, title_2, tousDroitsReserves_dict[lang])
    merge_content_with_style(docx_path, style_path, result_path)
    remove_empty_lines(result_path)
    add_page_break_before_h1(result_path)
    addFirstPages_spacing(result_path)
    addImages(result_path)



if __name__ == "__main__":
    basePath = ""
    imagePath = ""
    lang = "se"

    contentDocx = ""

    f = []
    for (dirpath, dirnames, filenames) in os.walk(basePath):
        f.extend(filenames)
        break

    for filename in filenames:
        if not "1.docx" in filename:
            contentDocx = basePath + filename
            break

    original_content = basePath + "original//1.docx"
    savestate = contentDocx.replace(".docx", "") + "_savestate.docx"

    titles = get_docx_title(original_content)
    title_1 = makeAnApiCall_Traduction_simple(titles[0], lang)
    title_2 = makeAnApiCall_Traduction_simple(titles[1], lang)

    result_path = basePath + title_1 + ".docx"

    save_in_case_shit_happens(contentDocx, savestate)
    add_firstPages(contentDocx, title_1, title_2, tousDroitsReserves_dict[lang])
    merge_content_with_style(contentDocx, original_content, result_path)
    remove_empty_lines(result_path)
    add_page_break_before_h1(result_path)
    addFirstPages_spacing(result_path)
    addImages(result_path)