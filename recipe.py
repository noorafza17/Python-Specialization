print("Welcome to the cooking chatbot")
print("You can ask for cooking recipes and more")
print("Type exit to leave \n")

recipes = {

"omelette": {

"ingredients": ["2 eggs", "Salt", "Oil", "Onions", "Green chili"],

"steps": [

"Crack the eggs into a bowl and whisk them.",

"Add salt, chopped onions, and chili.",

"Heat oil in a pan.",

"Pour the mixture and cook on medium heat.",

"Flip once the bottom is firm and finish cooking."

]

},

"fried rice": {

"ingredients": ["Cooked rice", "Egg", "Vegetables", "Soy sauce", "Oil"],

"steps": [

"Heat oil in a pan.",

"Fry vegetables for a minute.",

"Add egg and scramble it.",

"Add cooked rice and mix well.",

"Add soy sauce and stir for two minutes."

]

},

"tea": {

"ingredients": ["Water", "Tea leaves", "Sugar", "Milk"],

"steps": [

"Boil water.",

"Add tea leaves and boil for one minute.",

"Add milk and sugar.",

"Simmer for two minutes and serve."

]

}

}

while True:
    userInput=input("How can I support your cooking today: ")

    if "exit" in userInput:
        print("Thank You. Wishing you a seamless experience.")
        break
    if "ingredient" in userInput or "ingredients" in userInput:
        dish=userInput.replace("ingredients for","").replace("ingredients for","").strip()

        if dish in recipes:
            print("Required ingredients")
            for i in recipes[dish]["ingredients"]:
                print("-",i)
                print()
        else: 
            print("This dish is not in the current recipe list ")
    if "step" in userInput or "cook" in userInput:
        dish=userInput.replace("how to cook","").replace("steps of cooking","").strip()

        if dish in recipes:
            print("Step by step cooking process:")
            for index,step in enumerate(recipes[dish]["steps"],1):
                print(f"{index}. {step}")
                print()
        else: 
            print("This dish is not in the current recipe list ")


    
