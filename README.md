**🍴 RecipeBot – Your Smart Recipe Chatbot**

An intelligent recipe chatbot built with Streamlit and scikit-learn (TF-IDF + Cosine Similarity).
Just type in the name or description of a dish, and RecipeBot will instantly fetch the closest recipe with its ingredients, method, author, and link.


<img width="959" height="411" alt="image" src="https://github.com/user-attachments/assets/7a481d55-8a99-498e-b811-681c7492c146" />


**✨ Features**

🔍 Search recipes by name or description

📖 Get ingredients & cooking method step by step

👨‍🍳 Shows author and recipe URL if available

⚡ Built with Streamlit for an interactive UI

✅ Handles invalid queries gracefully with friendly error messages

**🖥️ UI Preview**

The app provides a clean and minimal interface:

Search Bar – enter a recipe name or description

Recipe Card – displays title, author, description

Ingredients Section – neatly listed items

Method Section – step-by-step cooking process

Link Button – direct access to full recipe


**📂 Project Structure**

📦 RecipeBot

 ┣ 📜 app.py              # Streamlit application
 
 ┣ 📜 recipes.json        # Dataset with recipes
 
 ┣ 📜 requirements.txt    # Dependencies
 
 ┗ 📜 README.md           # Project documentation

 **⚡ Installation & Usage**
 
**1️⃣ Clone Repository**
git clone https://github.com/asjadyousaf05/Recipes-ChatBot.git


**2️⃣ Install Dependencies**
pip install -r requirements.txt

**3️⃣ Run the App**
streamlit run app.py

**4️⃣ Open in Browser**

Go to: 👉 https://intent-recipe-chatbot.streamlit.app/

**📦 Requirements**

Dependencies are managed in requirements.txt:

streamlit==1.48.1
numpy==2.3.2
pandas==2.3.1
scikit-learn==1.7.1


(Exact versions will be auto-generated from your environment.)

**🌟 Future Improvements**

🗂️ Add categories (e.g., Dessert, Main Course)

🔊 Enable voice input for recipe search

🤖 Upgrade chatbot with LLM-powered responses (GPT, LLaMA, etc.)

📊 Recipe popularity or rating system

**❤️ Credits
**
Built with Streamlit

Recipe dataset (recipes.json)
