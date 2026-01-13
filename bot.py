import pyautogui
import time
from openai import OpenAI
import pyperclip
import os



client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"))

def is_last_message_from_sender(chat_lopg, sender_name = "Jd Dai"):
    # Split the chat log into individual messages
    messages = chat_lopg.strip().split("/2026]"[-1])
    if sender_name in messages:
        return False
    return True
    
   
  

 # click on the icon at coordinates (1153, 914)
pyautogui.click(1435, 235)
time.sleep(1) # wait for 1 second

while True:
   

    pyautogui.click(623, 115) # click to focus the text area
    pyautogui.moveTo(623, 115) # move to (1406, 861)
    pyautogui.dragTo(1365, 869, duration=1.0, button='left') # drag to (1406, 861) over 1 second

    pyautogui.hotkey('cmd', 'c') # copy selected text
    pyautogui.click(1363, 865)
    time.sleep(1.0) # wait for clipboard to update

    # retrieve text from clicpboard
    chat_history = pyperclip.paste()

    # print the retrieved text
    print(chat_history) 
   
    if is_last_message_from_sender(chat_history):

        completion = client.chat.completions.create(
            model="gpt-5",

            messages=[
                {"role": "system", "content": "You are  a person named Mukesh who speaks English as well as Nepali. He is from Nepal ans studing at university of wolverhampton. you analize as Mukesh"},
                {"role": "user", "content": chat_history}
            ]
        )
        response = completion.choices[0].message.content

        pyperclip.copy(response)

        pyautogui.click(687, 893)
        time.sleep(1.0) # wait for 1 second

        pyautogui.hotkey('cmd', 'v') # paste the response
        time.sleep(1.0) # wait for 1 second

        pyautogui.click(1367, 892) # click on send buttonc