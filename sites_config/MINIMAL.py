# urls = ["https://www.belgae.be/fr/wp-json/wp/v2", "https://www.belgae.be/en/wp-json/wp/v2", "https://www.belgae.be/nl/wp-json/wp/v2", "https://www.belgae.be/de/wp-json/wp/v2"]
urls = ["https://www.galleryminimalist.com/wp-json/wp/v2"]


# langs = ['en', 'ko', 'lt', 'es', 'ru', 'lv', 'fr', 'ua', 'hu', 'de', 'tr', 'no', 'pt', 'za', 'pl', 'it', 'id', 'ro', 'nl', 'ct', 'sk', 'zh', 'da', 'fi', 'ja', 'hr', 'sv']

# DONE FOR ALL
# langs = ['en']

# DONE FOR 3 FIRST
# langs = [ 'ko', 'lt', 'es']
# langs = ['lv', 'fr', 'hu', 'de', 'tr']

# langs = [ 'no', 'pt', 'za', 'pl', 'it']
langs = ["id", "ua", "ru", "sk", "ro", "nl"]
# langs = [ 'ct', 'zh', 'da', 'fi', 'ja', 'hr', 'sv']


# categories  --> 39 = Belgium  -  37 = Trends & Lifestyle  -  38 = Look & Style
categoriesName = [
    "Clothing",
    "Decoration / Art",
    "Furniture",
    "Mindset",
    "Self-care",
    "Travel",
]
cateforiesId = [68, 66, 65, 70, 67, 69]
imageHolderUrl = "https://www.galleryminimalist.com/imageHolder/wp-json/wp/v2"
baseUrl = "https://www.galleryminimalist.com/"

hasCollectionImage = False

hasImages = True

blogName = "Gallery Minimalist"
hasToTalkAboutBrand = True
featuredProductHasOverlay = True
featuredProductSlug = "/wp-content/uploads/sites/2/2023/10/overlay-3.jpg"

promptLang = "en"


# imageStyle = "belgian comics, comic-book, style. Ne représente pas de mots sur l'image."
imageStyle = "Style :  minimal, minimalism, flat, illustration. The result must be an image, an illustration, a painting or a drawing. "
# txtAuthorStyle = "You are a minimalist designer. You are also highly skilled in SEO writing and content optimization for the web. Take on an informative and energetic tone in your responses. Try to add factual facts and informtions. Do not talk about yourself in the text."
txtAuthorStyle = "You are highly skilled in SEO writing and content optimization for the web. Take on an informative, positive and energetic tone in your responses. Try to add factual facts and informtions. Do not talk about yourself in the text."
lang = "en-EN"  # used for languageTool api call : linkedList_textParts


titlePrompt = 'Write a title for a blog post, between 45 and 60 characters long, on this theme: "$$$"'

introPrompt = 'Write an introduction of around $$$ words for an article on this theme: "$$$". Criteria: the text must not be longer than 75 words.\nSplit the text in 10-30 words long paragraphs.'

chapterPrompt = "Find $$$ subheadings for a blog post on this theme: $$$. Each subtitle must cover a specific topic that is semantically different from the others. Each subtitle must be 55 characters maximum."

chapterContentPrompt = 'Write a text of approximately $$$ words on the following theme \n"$$$"\n\nWrite according to SEO rules. \nThe result must be in French. Spelling and grammar must be perfect. The text must be composed of several paragraphs of 30 to 60 words, with a line break after each paragraph.'

addListPrompt = "You can include lists if that makes sense."

tableOfContent = "Table of contents: "

textOptimization = "You're the best SEO copywriter in the world. Here's a text :\n\"$$$\"\n\n Improve this text to optimize its SEO ranking. Avoid using sentences that are too long or unnecessary adjectives. The text must be at least 160 words long. This is very important. You can to rewrite/iterate until it's complete. Divide the text into paragraphs of 20 to 45 words long. In particular, only proper nouns should be capitalized. Limit the use of the passive voice to no more than 5-10 % Of sentences. Try to keep sentences relatively short. Don't mention SEO copywriting in your answer. Their shouldn't been any grammar or spelling mistakes. Keep going until the text is perfect and all the conditions are met. Repeat the process untill grammar and spelling are perfects."
