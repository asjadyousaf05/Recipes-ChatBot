import streamlit as st
import json
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------- Load Data ----------------
with open("recipes.json") as file:
    data = json.load(file)

recipe_names = [r.get("Name") or "" for r in data]
descriptions = [r.get("Description") or "" for r in data]
combined = recipe_names + descriptions
all_text = []
for r in combined:
    all_text.append(str(r) or "")



vectorizer = TfidfVectorizer().fit(all_text)
threshold = 0.4  


def find_best_match(user_input):
    input_vec = vectorizer.transform([user_input])
    recipe_vecs = vectorizer.transform(recipe_names + descriptions)
    similarity = cosine_similarity(input_vec, recipe_vecs).flatten()

    best_index = similarity.argmax() % len(recipe_names)
    best_score = similarity.max()

    if best_score < threshold:
        return None
    return data[best_index]

def chatbot_response(user_input):
    recipe = find_best_match(user_input)
    if recipe is None:
        return None
    
    return {
        "Name": recipe.get("Name", "Unknown"),
        "Author": recipe.get("Author", "Unknown"),
        "Description": recipe.get("Description", "No Description Available"),
        "Ingredients": recipe.get("Ingredients", []),
        "Method": recipe.get("Method", []),
        "url": recipe.get("url", "No Url")
    }


st.set_page_config(page_title="🍴 RecipeBot", page_icon="🍲", layout="centered")

st.title("🍴 RecipeBot")
st.write("Ask me about a recipe and I’ll show you the details!")


user_input = st.text_input("🔍 Enter recipe name or description:")

if user_input:
    response = chatbot_response(user_input)
    if response is None:
        st.error("❌ Sorry, I couldn’t find a matching recipe. Please try another one.")
    else:
        st.subheader(f"🍽️ Recipe: {response['Name']}")
        st.markdown(f"**👨‍🍳 Author:** {response['Author']}")
        st.markdown(f"**📖 Description:** {response['Description']}")

        st.markdown("### 📝 Ingredients")
        for ing in response["Ingredients"]:
            st.write(f"- {ing}")

        st.markdown("### 📌 Method")
        for step in response["Method"]:
            st.write(f"- {step}")

        st.markdown(f"🔗 [View Full Recipe Here]({response['url']})")

st.markdown("---")
st.caption("Made with ❤️ using Streamlit")



