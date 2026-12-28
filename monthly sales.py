import requests
import matplotlib.pyplot as plt
import json
import threading
import ollama
from ollama import chat
from ollama import ChatResponse

# Toggle between BTC and TESLA endpoints

url = "https://oracleapex.com/ords/ifs244_4389488/Ot_api/sale/monthly/"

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
    print(local_models['models'][0])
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
        while state == True:
            user_response = input("\nenter your response: ")
            messages.append({       #prompt to ground model
                'role': 'system',
                'content': f'you are an assistant who must respond to questions referring to {str_data} questions that dont refer it to are to respond with not relevant'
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
            else:              #end loop and exit program
                state = False
                quit()
            # i += 1



    ######################################################################################

    months = []

    revenue = []

    if "items" in my_data:

        for row in my_data["items"]:
            month = row.get("month")

            total = row.get("total_revenue")

            print(f"{month} | {total}")

            months.append(month)

            revenue.append(float(total))  # ensure numeric



    else:

        print("No items found in the API response.")

    #  VISUALISATION PART (THIS IS WHAT YOU NEEDED)

    plt.figure()

    plt.plot(months, revenue, marker='o', linestyle='-', color='blue', label='Revenue')

    # Optional second line for extra marks (shows deeper analysis)

    units = [row.get("units_sold") for row in my_data["items"]]

    plt.plot(months, units, marker='s', linestyle='--', color='green', label='Units Sold')

    plt.title("Monthly Sales Performance")

    plt.xlabel("Month")

    plt.ylabel("Revenue (R)")

    plt.xticks(rotation=45)

    plt.legend()  # shows labels for lines

    plt.tight_layout()

    ############################################################
    my_response = threading.Thread(target=model_response)

    my_response.start()
    ##############################################################

    plt.show()



else:

    print(f"Connection failed. Status code: {response.status_code}")