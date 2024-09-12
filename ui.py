# ui.py
# Legacy code of previous state of the soft

import os
import sys

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)

import tkinter as tk

import ttkthemes

import mains.generate_blog_post_steps.directories as directories
import mains.generate_blog_post_steps.publish_post as publishContent
import mains.mains_vars as mains_vars
import sites_config.actual_config as actual_config


def on_closing():
    sys.exit(1)

# Fix to make code work without graphical environment
root = None
if (not actual_config.isScheduled):
    root = tk.Tk()
    root.withdraw()

popup = None
varImgList = None
varTagList = None
varWebsiteList = None
listOfRadioButtonVar = []
listOfRadioButtonVar_tags = []


#########  UI  -  actions  #########


def on_closing():
    try:
        publishContent.closeDocument()
    except Exception:
        pass
    sys.exit(1)


def close_popup():
    global popup
    popup.destroy()


def close_popup_finished():
    global popup
    directories.undoTasks()
    popup.destroy()


def close_popup_andSetStaticChapters():
    close_popup()
    mains_vars.hasStaticChapters = True


def close_popup_andSetStaticChapters_2():
    close_popup()
    mains_vars.hasStaticChapters = True
    mains_vars.hasToUseTemplate = True


def close_popup_andSetCollectionImages():
    close_popup()
    mains_vars.hasCollectionImages = True


def close_popup_andSetNoCollectionImages():
    close_popup()
    mains_vars.hasCollectionImages = False


def select_number():
    global listOfRadioButtonVar
    mains_vars.listOfSelectedChapters = []
    for radioButtonVar in listOfRadioButtonVar:
        if radioButtonVar.get() != 0:
            mains_vars.listOfSelectedChapters.append(radioButtonVar.get())
    close_popup()


def select_collection():
    global varImgList
    mains_vars.listOfSelectedCollections.append(varImgList.get())
    close_popup()


def select_tags():
    global varTagList
    mains_vars.listOfSelectedTags = []
    for radioButtonVar in listOfRadioButtonVar_tags:
        if radioButtonVar.get() != 0:
            mains_vars.listOfSelectedTags.append(radioButtonVar.get())
    close_popup()


def select_website():
    global varWebsiteList
    if varWebsiteList.get() == "LPDB":
        var = "L"
    elif varWebsiteList.get() == "Belgae":
        var = "B"
    elif varWebsiteList.get() == "Vin":
        var = "V"
    mains_vars.selectedWebsite = var
    close_popup()


#########  UI  -  pop-ups  #########


def baseStylePopup():
    global popup
    popup = tk.Toplevel(root)
    style = ttkthemes.ThemedStyle(root)
    style.set_theme("plastik")


def createBlockingPopUp(articleTitle, msg):
    global popup
    baseStylePopup()
    label = tk.Label(popup, text=articleTitle + "\n" + msg, font=("Arial", 12), padx=20)
    label.pack(pady=15)
    ok_button = tk.Button(popup, text="OK", command=close_popup)
    ok_button.pack(pady=15)
    popup.update()
    popup.protocol("WM_DELETE_WINDOW", on_closing)
    root.wait_window(popup)


def createBlockingPopUp_finished(articleTitle, msg):
    global popup
    baseStylePopup()
    label = tk.Label(popup, text=articleTitle + "\n" + msg, font=("Arial", 12), padx=20)
    label.pack(pady=15)
    ok_button = tk.Button(popup, text="OK", command=close_popup_finished)
    ok_button.pack(pady=15)
    popup.update()
    popup.protocol("WM_DELETE_WINDOW", on_closing)
    root.wait_window(popup)


def createBlockingPopUp_static_chapters():
    global popup
    mains_vars.hasToUseTemplate = False
    baseStylePopup()
    label = tk.Label(popup, text="Has static chapters ?", font=("Arial", 12), padx=20)
    label.pack(pady=15)
    ok_button = tk.Button(popup, text="Nothing bro", command=close_popup)
    ok_button.pack(pady=15)
    ok_button = tk.Button(
        popup, text="STATIC CHAPTERS", command=close_popup_andSetStaticChapters
    )
    ok_button.pack(pady=15)
    ok_button = tk.Button(
        popup, text="TEMPLATE TO USE", command=close_popup_andSetStaticChapters_2
    )
    ok_button.pack(pady=15)
    label2 = tk.Label(
        popup,
        text="REMOVE PREVIOUS .docs FILES IF NEED NEWS",
        font=("Arial", 12),
        padx=20,
    )
    label2.pack(pady=15)
    popup.update()
    popup.protocol("WM_DELETE_WINDOW", on_closing)
    root.wait_window(popup)


def createBlockingPopUp_willHaveCollectionImages():
    global popup
    baseStylePopup()
    label = tk.Label(popup, text="Collectio images ?", font=("Arial", 12), padx=20)
    label.pack(pady=15)
    ok_button = tk.Button(popup, text="yes", command=close_popup_andSetCollectionImages)
    ok_button.pack(pady=15)
    ok_button = tk.Button(
        popup, text="no", command=close_popup_andSetNoCollectionImages
    )
    ok_button.pack(pady=15)
    popup.update()
    popup.protocol("WM_DELETE_WINDOW", on_closing)
    root.wait_window(popup)


def createComboBox_numSelect(chapNb, title):
    global popup
    global listOfRadioButtonVar
    global listOfSelectedCollections

    baseStylePopup()

    listOfSelectedCollections = []

    label = tk.Label(
        popup,
        text="Quelles chapitres avec images/liens de collection pour     " + title,
    )
    label.pack(pady=15, padx=10)

    rangeInt = range(chapNb)
    listOfRadioButtonVar = []
    for i in rangeInt:
        var = tk.IntVar()
        listOfRadioButtonVar.append(var)
        R = tk.Radiobutton(
            popup, text=str(i + 1), variable=var, value=i + 1, command=None
        )
        R.pack(anchor=tk.W)

    ok_button = tk.Button(popup, text="Ok", command=select_number)
    ok_button.pack(pady=15)
    popup.update()
    popup.protocol("WM_DELETE_WINDOW", on_closing)
    root.wait_window(popup)


def createComboBox_chapterSelect():
    global popup
    global varImgList
    baseStylePopup()

    label = tk.Label(popup, text="Quelle collection :")
    label.pack(pady=15, padx=10)

    canvas = tk.Canvas(popup)
    scrolly = tk.Scrollbar(popup, orient="vertical", command=canvas.yview)

    listOfRadioButtonVar = []
    varImgList = tk.StringVar()
    i = 0

    f = []
    for dirpath, dirnames, filenames in os.walk(actual_config.imagesCollectionPath):
        f.extend(filenames)
        break
    for img in f:
        listOfRadioButtonVar.append(varImgList)
        R = tk.Radiobutton(
            popup, text=img, variable=varImgList, value=img, command=None
        )
        R.pack(anchor=tk.W)
        canvas.create_window(0, i * 30, anchor="nw", window=R, height=50)
        i += 1

    ok_button = tk.Button(popup, text="Ok", command=select_collection)
    ok_button.pack(pady=15)

    canvas.configure(scrollregion=canvas.bbox("all"), yscrollcommand=scrolly.set)

    canvas.pack(fill="both", expand=True, side="left")
    scrolly.pack(fill="y", side="right")

    popup.update()
    popup.protocol("WM_DELETE_WINDOW", on_closing)
    root.wait_window(popup)


def createComboBox_websiteSelect():
    global popup
    global varWebsiteList
    global listOfWebsites
    baseStylePopup()

    label = tk.Label(popup, text="Quel site :")
    label.pack(pady=15, padx=10)

    canvas = tk.Canvas(popup)
    scrolly = tk.Scrollbar(popup, orient="vertical", command=canvas.yview)

    listOfRadioButtonVar = []
    varWebsiteList = tk.StringVar()
    i = 0

    for website in listOfWebsites:
        listOfRadioButtonVar.append(varWebsiteList)
        R = tk.Radiobutton(
            popup, text=website, variable=varWebsiteList, value=website, command=None
        )
        R.pack(anchor=tk.W)
        canvas.create_window(0, i * 30, anchor="nw", window=R, height=50)
        i += 1

    ok_button = tk.Button(popup, text="Ok", command=select_website)
    ok_button.pack(pady=15)

    canvas.configure(scrollregion=canvas.bbox("all"), yscrollcommand=scrolly.set)

    canvas.pack(fill="both", expand=True, side="left")
    scrolly.pack(fill="y", side="right")

    popup.update()
    popup.protocol("WM_DELETE_WINDOW", on_closing)
    root.wait_window(popup)
