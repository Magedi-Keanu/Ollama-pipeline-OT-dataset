import requests
import matplotlib.pyplot as plt
import json
import threading
import ollama
from ollama import chat
from ollama import ChatResponse

# Toggle between BTC and TESLA endpoints

url = "https://oracleapex.com/ords/ifs244_4389488/Ot_api/products/top/"

headers = {

    "Accept": "application/json",

    "Host": "oracleapex.com",

    "User-Agent": "Mozilla/5.0 Firefox/149.0"

}

response = requests.get(url, headers=headers)

#########################################################
#check if model is installed otherwise install model
def get_model():
    local_models = ollama.list()
    for model in local_models['models']:

        if model['model'] == 'gemma3:1b':
             print('using model: gemma3:1b')
             break
        else:
            print("Downloading model...")
            ollama.pull('gemma3:1b')
            print("Model installed successfully!")
            break

get_model()
#########################################################

if response.status_code == 200:

    print("Connection successful!")

    my_data = response.json()

    print(my_data)

    #################################################################################################

    str_data = json.dumps(my_data["items"])


    def model_response():  # function to create a loop for model response
        print("This is a chat with Gemma3:1b model. type exit to end the thread")
        messages = []  # array for keeping messages to maintain context
        state = True
        while state != False:
            user_response = input("\nenter your response: ")
            messages.append({       #prompt to ground model
                'role': 'system',
                'content': f'you are an assistant who must respond to questions referring to {str_data} questions that dont refer it to are to responded with not relevant'
            })
            messages.append(       #user response is given as prompt
                {
                    'role': 'user',
                    'content': user_response
                }, )
            print(messages)
            if user_response != "exit":
                response: ChatResponse = chat(model='gemma3:1b', messages=messages)
                print(response['message']['content'])
                # for chunk in response:
                #    print(chunk.message.content, end="", flush=True)
                #    messages.append(chunk.message)
                messages.append(
                    {
                        'role': 'user',
                        'content': "user_response"
                    }, )
            else:            #end loop and exit program
                state = False
                quit()



    ######################################################################################

    if "items" in my_data:

        product_names = []

        revenues = []

        for row in my_data["items"]:
            name = row.get("product_name", "N/A")

            revenue = row.get("revenue", 0)

            print(name)

            product_names.append(name)

            revenues.append(revenue)

        # ---- SORT DATA (highest revenue first) ----

        combined = list(zip(product_names, revenues))

        combined.sort(key=lambda x: x[1], reverse=True)

        product_names, revenues = zip(*combined)

        # =========================

        # PIE CHART (Bright Colors)

        # =========================

        plt.figure(figsize=(8, 8))

        pie_colors = [

            "#FF5733",  # red-orange

            "#33FF57",  # green

            "#3357FF",  # blue

            "#FFC300",  # yellow

            "#8E44AD",  # purple

            "#00CED1",  # turquoise

            "#FF69B4",  # pink

            "#A0522D",  # brown

            "#2ECC71",  # emerald

            "#E74C3C"  # red

        ]

        # Highlight the top product

        explode = [0.1] + [0] * (len(product_names) - 1)

        plt.pie(

            revenues,

            labels=product_names,

            autopct='%1.1f%%',

            startangle=140,

            colors=pie_colors,

            explode=explode,

            shadow=True

        )

        plt.title("Revenue Share by Top Products")

        plt.tight_layout()

        ############################################################
        my_response = threading.Thread(target=model_response)

        my_response.start()
        ##############################################################

        plt.show()



    else:

        print("No items found in the API response.")



else:

    print(f"Connection failed. Status code: {response.status_code}")