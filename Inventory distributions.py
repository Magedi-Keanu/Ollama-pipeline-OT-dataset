import json
import requests
import matplotlib.pyplot as plt
import threading
import ollama
from ollama import chat
from ollama import ChatResponse






# Inventory Distribution Endpoint

url = "https://oracleapex.com/ords/ifs244_4389488/Ot_api/inventory/distribution/"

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



#################################################################################################
    str_data = json.dumps(my_data["items"])

    def model_response():  # function to create a loop for model response
        print("This is a chat with Gemma3:1b model. type exit to end the thread")
        messages = []  # array for keeping messages to maintain context
        state = True
        while state != False:
            user_response = input("\nenter your response: ")
            # prompt to ground model
            messages.append({
                'role': 'system',
                'content': f'you are an assistant who must respond to questions referring to data:{str_data}. questions that dont refer to data to are to be responded with not relevant.'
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
                """messages.append(
                    {
                        'role': 'user',
                        'content': "user_response"
                    }, )"""
            else:
                state = False#end loop and exit program
                quit()
            #i += 1

######################################################################################




    warehouse_names = []

    total_inventory = []

    if "items" in my_data:

        for row in my_data["items"]:
            warehouse = row.get("warehouse_name", "N/A")

            inventory = row.get("total_inventory", 0)

            #print(f"Warehouse: {warehouse} | Total Inventory: {inventory}")

            warehouse_names.append(warehouse)

            total_inventory.append(inventory)

        # -------------------------------

        # VISUALIZATION: Inventory Distribution

        # -------------------------------

        plt.figure(figsize=(10, 6))

        plt.bar(warehouse_names, total_inventory)

        plt.title("Inventory Distribution by Warehouse")

        plt.xlabel("Warehouse Name")

        plt.ylabel("Total Inventory")

        plt.xticks(rotation=45)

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
    


