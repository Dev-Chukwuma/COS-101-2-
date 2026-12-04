import tkinter as tk
from tkinter import ttk

translations = {
    "hello": {
        "Igbo": "Ndewo",
        "Hausa": "Sannu",
        "Yoruba": "Pẹlẹ o",
        "Idoma": "À gbè hìì",
        "Tiv": "M sugh u"
    },
    "thank you": {
        "Igbo": "Daalụ",
        "Hausa": "Na gode",
        "Yoruba": "Ẹ ṣé",
        "Idoma": "Ainya / Ahinya",
        "Tiv": "M sugh 7"
    },
    "good morning": {
        "Igbo": "Ụtụtụ ọma",
        "Hausa": "Ina kwana",
        "Yoruba": "Ẹ káàárọ̀",
        "Idoma": "Nmaochi",
        "Tiv": "U nder"
    },
    "good night": {
        "Igbo": "Ka chi foo",
        "Hausa": "Barka da dare",
        "Yoruba": "Ó dàárọ̀",
        "Idoma": "Nmoo",
        "Tiv": "Yav dedo"
    },
    "water": {
        "Igbo": "Mmiri",
        "Hausa": "Ruwa",
        "Yoruba": "Omi",
        "Idoma": "Ènyí",
        "Tiv": "Mngerem"
    },
    "food": {
        "Igbo": "Nri",
        "Hausa": "Abinci",
        "Yoruba": "Oúnjẹ",
        "Idoma": "Odre",
        "Tiv": "Kwaghyan"
    },
    "house": {
        "Igbo": "Ụlọ",
        "Hausa": "Gida",
        "Yoruba": "Ilé",
        "Idoma": "Ole",
        "Tiv": "Ya"
    },
    "school": {
        "Igbo": "Ụlọ akwụkwọ",
        "Hausa": "Makaranta",
        "Yoruba": "Ilé ẹ̀kọ́",
        "Idoma": "Inokpa",
        "Tiv": "Ikyogh"
    },
    "book": {
        "Igbo": "Akwụkwọ",
        "Hausa": "Littafi",
        "Yoruba": "Ìwé",
        "Idoma": "Okpa",
        "Tiv": "Takerada"
    },
    "friend": {
        "Igbo": "Enyi",
        "Hausa": "Aboki",
        "Yoruba": "Ọ̀rẹ́",
        "Idoma": "Oya",
        "Tiv": "Huror"
    },
    "mother": {
        "Igbo": "Nne",
        "Hausa": "Uwa",
        "Yoruba": "Ìyá",
        "Idoma": "Ene",
        "Tiv": "Ngo"
    },
    "father": {
        "Igbo": "Nna",
        "Hausa": "Uba",
        "Yoruba": "Bàbá",
        "Idoma": "Ada",
        "Tiv": "Baba"
    },
    "child": {
        "Igbo": "Nwa",
        "Hausa": "Yaro",
        "Yoruba": "Ọmọ",
        "Idoma": "Oyi",
        "Tiv": "Wan"
    },
    "love": {
        "Igbo": "Ịhụnanya",
        "Hausa": "Ƙauna",
        "Yoruba": "Ìfẹ́",
        "Idoma": "Ihotu",
        "Tiv": "Dooshima"
    },
    "come": {
        "Igbo": "Bịa",
        "Hausa": "Zo",
        "Yoruba": "Wá",
        "Idoma": "Wā",
        "Tiv": "Va"
    },
    "go": {
        "Igbo": "Gaa",
        "Hausa": "Je",
        "Yoruba": "Lọ",
        "Idoma": "Nyɔ",
        "Tiv": "Za"
    },
    "sit": {
        "Igbo": "Nọdụ ala",
        "Hausa": "Zauna",
        "Yoruba": "Jókòó",
        "Idoma": "Chíchē",
        "Tiv": "Tema nya"
    },
    "eat": {
        "Igbo": "Rie",
        "Hausa": "Ci",
        "Yoruba": "Jẹun",
        "Idoma": "Lé",
        "Tiv": "Yan"
    },
    "drink": {
        "Igbo": "Ṅụọ",
        "Hausa": "Sha",
        "Yoruba": "Mu",
        "Idoma": "Gwá",
        "Tiv": "Ma"
    },
    "welcome": {
        "Igbo": "Nnọọ",
        "Hausa": "Barka da zuwa",
        "Yoruba": "Ẹ káàbọ̀",
        "Idoma": "Ainya owa",
        "Tiv": "M sugh u Za Van"
    }
}





languages = ["Igbo", "Hausa", "Yoruba", "Idoma", "Tiv"]


def translate_word():

    word = word_entry.get().strip().lower()
    language = language_box.get()

    if not word:
        result_label.config(text="Enter a word.")
        return

    if not language:
        result_label.config(text="Select a language.")
        return






    for english_word, language_data in translations.items():

        if word == english_word:

            translation = language_data[language]

            result_label.config(
                text=f"{language}: {translation}"
            )

            return

    result_label.config(text="Word not available.")
    
 




window = tk.Tk()

window.title("Translation System")
window.geometry("500x250")


language_label = tk.Label(
    window,
    text="Select Language:"
)

language_label.pack()


language_box = ttk.Combobox(
    window,
    values=languages,
    state="readonly"
)

language_box.pack()


word_label = tk.Label(
    window,
    text="Enter English Word:"
)

word_label.pack()


word_entry = tk.Entry(
    window,
    width=30
)

word_entry.pack()
        
    
    


translate_button = tk.Button(
    window,
    text="Translate",
    command=translate_word
)

translate_button.pack()


result_label = tk.Label(
    window,
    text=""
)

result_label.pack()


window.mainloop()
