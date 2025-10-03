# Run below commands to install required packages
# pip install pandas
# pip install fsspec
# pip íntall huggingface_hub

import pandas as pd
# from collections import Counter
# import re
# import nltk
# from nltk.corpus import stopwords
# nltk.download('stopwords')
# stop_words = set(stopwords.words('english'))

df = pd.read_csv("hf://datasets/Devika03/Research_Paper_Summarization_Dataset/Research paper summarization dataset - Sheet1.csv")


df["text"] = df["Paper Title"] + " " + df["Abstract"]

class Data:
    def __init__(self):
        self.df = pd.read_csv("hf://datasets/Devika03/Research_Paper_Summarization_Dataset/Research paper summarization dataset - Sheet1.csv")
        self.df["text"] = self.df["Paper Title"] + " " + self.df["Abstract"]

    def get_data(self, idx: int): # --> str
        #return [text for text in self.df["text"].dropna()]
        return self.df["text"].dropna()[idx]













# print("All papers:", len(df))
# lst = []
# for a in df["text"].dropna():
#     words = re.findall(r'\b\w+\b', a.lower())
#     lst += words
# print(Counter(lst).most_common(50))

# ex_lst = []
# for word, count in Counter(lst).most_common(50):
#     num = 0
#     for a in df["text"].dropna():
#         words = re.findall(r'\b\w+\b', a.lower())
#         if word in words:
#             num += 1
#     ex_lst += [(word, count, num)]

# df_ex = pd.DataFrame(ex_lst, columns=["Word", "Total Count", "Number of Papers"])
# df_ex.to_excel("Research_Paper_Summarization_Dataset.xlsx", index=False)
# print("Excel file saved.")

# for ptype in df["Topic"].unique():
#     df1 = df[df["Topic"] == ptype]
#     print(ptype)
#     print(len(df1))
#     lst = []
#     for text in df1["text"].dropna():
#         a = re.findall(r'\b\w+\b', text.lower())
#         #filtered_lst = [word for word in a if word not in stop_words]
#         # print(text)
#         # print(a)
#         # print(filtered_lst)
#         #lst += filtered_lst
#         lst += a
    
#     print(Counter(lst).most_common(50))
    
#     print("\n")

#     ex_lst = []
#     for word, count in Counter(lst).most_common(50):
#         num = 0
#         for a in df1["text"].dropna():
#             words = re.findall(r'\b\w+\b', a.lower())
#             if word in words:
#                 num += 1
#         ex_lst += [(word, count, num)]
#     df_ex = pd.DataFrame(ex_lst, columns=["Word", "Total Count", "Number of Papers"])
#     df_ex.to_excel(f"Research_Paper_Summarization_Dataset_{ptype}.xlsx", index=False)

    
    

