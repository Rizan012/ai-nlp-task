import json
import re
import spacy
#from nltk.stem import PorterStemmer

#path and spacy setup
nlp = spacy.load("en_core_web_sm")
tickets_json_path = r"data/support_tickets.json"
#stemmer = PorterStemmer()


def clean_tickets(tickets_list:list):

    #unique id speration
    unique_tickets = set()
    unique_tickets_list = []

    for ticket in tickets_list:
        if ticket["ticket_id"] not in unique_tickets:
            unique_tickets.add(ticket["ticket_id"])
            unique_tickets_list.append(ticket)

    #empty query inspection
    cleaned_tickets_list = []

    for ticket in unique_tickets_list:
        query = ticket["query"]
        if query is not None and query.strip():
            cleaned_tickets_list.append(ticket)


    #tags removal
    for ticket in cleaned_tickets_list:
        query = ticket["query"].strip()

        ticket["query"] = re.sub(r"<.*?>", " ", query).strip()

    return cleaned_tickets_list


def preprocess_text(query:str)->list:

    stop_words = {
    "the", "is", "on", "and", "do", "i", "my", "to", "from",
    "or", "can", "how", "what", "after", "a", "an", "are",
    "was", "were", "be", "been", "being", "in", "at", "of",
    "for", "with", "by", "as", "it", "this", "that", "these",
    "those", "am", "have", "has", "had", "will", "would",
    "could", "should", "not", "but", "if", "then", "than",
    "so", "we", "you", "your", "he", "she", "they", "them",
    "their", "our", "us", "me", "there", "here", "when",
    "where", "why", "which", "who", "all", "any", "some",
    "more", "very", "just", "also", "about", "up", "out",
    "many", "get"
    }

    query = query.lower()
    query = re.sub(r"[^a-zA-Z0-9\s]","", query)  
    tokens  = query.split()

    tokens = [words for words in tokens if words not in stop_words]

    # spacy lemmatization
    doc = nlp(" ".join(tokens))
    tokens = [token.lemma_ for token in doc]

    #tokens = [stemmer.stem(word) for word in tokens] #nltk for stemming

    return tokens



def analyze_tickets(cleaned_tickets_list: list) -> dict:
    category_count = {}
    tokens_count = {}

    #category freq count
    for ticket in cleaned_tickets_list:
        category = ticket["category"]
        category_count[category] = category_count.get(category, 0) + 1

        #word freq count
        for token in ticket["tokens"]:
            tokens_count[token] = tokens_count.get(token, 0) + 1

    return category_count, tokens_count


#json file load
with open(tickets_json_path,"r") as json_file:
    tickets_list = json.load(json_file)

cleaned_tickets_list = clean_tickets(tickets_list)


for ticket in cleaned_tickets_list:
    tokens = preprocess_text(ticket["query"])
    ticket["tokens"] = tokens

category_count, tokens_count = analyze_tickets(cleaned_tickets_list)


print("Category Counts:", category_count)

print("\nTop 5 Keywords")
top_keywords = sorted(tokens_count, key=tokens_count.get, reverse=True)[:5]
for token in top_keywords:
    print(f"{token}:{tokens_count[token]}")

#save cleaned tickets to json
output_path = "data/cleaned_tickets.json"
with open(output_path, "w") as json_file:
    json.dump(cleaned_tickets_list, json_file, indent=4)
