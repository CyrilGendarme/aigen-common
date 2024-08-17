
urls = ["https://www.sensei-editions.com/wp-json/wp/v2"]

langs = [
    "en",
    "es",
    # "fr",
    # "de",
    # "no",
    # "pt",
    # "pl",
    # "it",
    # "nl",
    # "ct",
    # "zh",
    # "da",
    # "fi",
    # "ja",
    # "sv",
    # "lu"
]

imageHolderUrl = "https://www.sensei-editions.com/imageHolder/wp-json/wp/v2"
baseUrl = "https://www.sensei-editions.com/"

hasCollectionImage = False

hasImages = True

blogName = "Sensei Editions"
hasToTalkAboutBrand = True
featuredProductHasOverlay = False

promptLang = "en"

imageStyle = "Style : flat, illustration, colorfull. The result must be an image, an illustration, a painting or a drawing. "
# txtAuthorStyle = "You are a minimalist designer. You are also highly skilled in SEO writing and content optimization for the web. Take on an informative and energetic tone in your responses. Try to add factual facts and informtions. Do not talk about yourself in the text."
txtAuthorStyle = "You are highly skilled in SEO writing and content optimization for the web. Take on an informative, positive and energetic tone in your responses. Try to add factual facts and informtions. Do not talk about yourself in the text."

titlePrompt = 'Write a title for a blog post, between 45 and 60 characters long, on this theme: "$$$"'

introPrompt = 'Write an introduction of around $$$ words for an article on this theme: "$$$". Criteria: the text must not be longer than 75 words.\nSplit the text in 10-30 words long paragraphs.'

chapterPrompt = "Find $$$ subheadings for a blog post on this theme: $$$. Each subtitle must cover a specific topic that is semantically different from the others. Each subtitle must be 55 characters maximum."

chapterContentPrompt = 'Write a text of approximately $$$ words on the following theme \n"$$$"\n\nWrite according to SEO rules. \nThe result must be in French. Spelling and grammar must be perfect. The text must be composed of several paragraphs of 30 to 60 words, with a line break after each paragraph.'

addListPrompt = "You can include lists if that makes sense."

tableOfContent = "Table of contents: "

textOptimization = "You're the best SEO copywriter in the world. Here's a text :\n\"$$$\"\n\n Improve this text to optimize its SEO ranking. Avoid using sentences that are too long or unnecessary adjectives. The text must be at least 160 words long. This is very important. You can to rewrite/iterate until it's complete. Divide the text into paragraphs of 20 to 45 words long. In particular, only proper nouns should be capitalized. Limit the use of the passive voice to no more than 5-10 % Of sentences. Try to keep sentences relatively short. Don't mention SEO copywriting in your answer. Their shouldn't been any grammar or spelling mistakes. Keep going until the text is perfect and all the conditions are met. Repeat the process untill grammar and spelling are perfects."
